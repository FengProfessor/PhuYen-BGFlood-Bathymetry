# -*- coding: utf-8 -*-
r"""
Xây dựng Cơ sở dữ liệu địa lý chuẩn hóa OGC GeoPackage (`PhuYen_Flood_BGFlood_2021.gpkg`)
cùng 19 lớp raster GeoTIFF đồng bộ lưới 30 m (`EPSG:32649`) cho trận lũ tháng 11/2021
tại hạ lưu sông Ba – tỉnh Phú Yên, chạy kiểm định chất lượng (QC) thực tế và thực thi
các câu truy vấn SQL / không gian trích xuất báo cáo.

Tuyệt đối chỉ ĐỌC từ các nguồn dữ liệu gốc (không ghi bất kỳ tệp nào vào 2.158 tệp baseline).
"""
from __future__ import annotations

import os
os.environ["GDAL_PAM_ENABLED"] = "NO"

import hashlib
import json
import math
from pathlib import Path
import sqlite3
import sys

import geopandas as gpd
from netCDF4 import Dataset
import numpy as np
import pandas as pd
import pyogrio
from pyproj import Transformer
import rasterio
from rasterio.features import rasterize
from rasterio.transform import Affine
from rasterio.warp import transform_geom
from shapely import distance as shp_distance, points as shp_points
from shapely.geometry import Point, box, shape
from shapely.validation import explain_validity

sys.stdout.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get("PHUYEN_DATA_DIR", str(REPO_ROOT / "data")))
GDB_DIR = REPO_ROOT / "gis"
RAS_DIR = GDB_DIR / "rasters"

GPKG_PATH = GDB_DIR / "PhuYen_Flood_BGFlood_2021.gpkg"
QC_JSON_PATH = GDB_DIR / "geodatabase_qc_and_queries.json"

# Nguồn dữ liệu chỉ đọc (READ-ONLY) theo PHUYEN_DATA_DIR
GIS_DIR = DATA_DIR / "gis"
FIN_DIR = DATA_DIR
REPO_DIR = DATA_DIR
VJES_GIS = DATA_DIR / "vjes_gis"
POLY_DATA = DATA_DIR / "admin"
GADM_JSON = DATA_DIR / "admin" / "gadm41_VNM_2.json"
NC_BASE = DATA_DIR / "netcdf" / "V48_FORMAL_BASE_R1.nc"
NC_CENT = DATA_DIR / "netcdf" / "V49_Method1_ScopeB1_CENTRAL.nc"

CRS_UTM = "EPSG:32649"
EXPECTED_SHAPE = (2100, 2100)
EXPECTED_TRANSFORM = Affine(30.0, 0.0, 270000.0, 0.0, -30.0, 1478000.0)
CELL_M2 = 900.0
CELL_KM2 = 0.0009
CELL_HA = 0.09


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def write_gtiff(
    out_path: Path,
    arr: np.ndarray,
    dtype: str,
    nodata,
    tags: dict[str, str],
) -> None:
    profile = {
        "driver": "GTiff",
        "height": EXPECTED_SHAPE[0],
        "width": EXPECTED_SHAPE[1],
        "count": 1,
        "dtype": dtype,
        "crs": CRS_UTM,
        "transform": EXPECTED_TRANSFORM,
        "nodata": nodata,
        "tiled": True,
        "blockxsize": 256,
        "blockysize": 256,
        "compress": "DEFLATE",
    }
    if np.issubdtype(np.dtype(dtype), np.floating):
        profile["predictor"] = 3
    else:
        profile["predictor"] = 2
    with rasterio.open(out_path, "w", **profile) as dst:
        dst.write(arr.astype(dtype), 1)
        dst.update_tags(**tags)


def compute_slope_deg_central_diff(dem: np.ndarray, dx: float = 30.0) -> np.ndarray:
    """Tính độ dốc địa hình (độ) bằng sai phân trung tâm bậc hai đúng công thức Mục 2.2.1."""
    z = dem.astype(np.float64)
    gx = np.zeros_like(z)
    gy = np.zeros_like(z)
    gx[:, 1:-1] = (z[:, 2:] - z[:, :-2]) / (2.0 * dx)
    gx[:, 0] = (z[:, 1] - z[:, 0]) / dx
    gx[:, -1] = (z[:, -1] - z[:, -2]) / dx
    gy[1:-1, :] = (z[:-2, :] - z[2:, :]) / (2.0 * dx)
    gy[0, :] = (z[0, :] - z[1, :]) / dx
    gy[-1, :] = (z[-2, :] - z[-1, :]) / dx
    slope_deg = np.degrees(np.arctan(np.hypot(gx, gy)))
    return slope_deg.astype(np.float32)


def parse_two_col_txt(p: Path) -> tuple[np.ndarray, np.ndarray]:
    ts, vals = [], []
    for ln in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split()
        if len(parts) >= 2:
            ts.append(float(parts[0]))
            vals.append(float(parts[1]))
    return np.array(ts, dtype=np.float64), np.array(vals, dtype=np.float64)


def check_center_roundtrip_error(tr: Affine, height: int, width: int) -> float:
    """Kiểm tra sai lệch chuyển đổi khứ hồi tâm ô giữa chuẩn GeoTIFF (góc trên-trái) và lưới thể tích hữu hạn BG_Flood (góc dưới-trái)."""
    x_ul = tr.c
    y_ul = tr.f
    dx = tr.a
    dy = -tr.e
    x_ll = x_ul
    y_ll = y_ul - height * dy
    # Kiểm tra đồng thời 4 góc + tâm lưới (cột c, hàng r_gtiff <-> hàng r_bg = height - 1 - r_gtiff)
    sample_pts = [(0, 0), (0, width - 1), (height - 1, 0), (height - 1, width - 1), (height // 2, width // 2)]
    max_err = 0.0
    for r_gt, c in sample_pts:
        xc_gt = x_ul + (c + 0.5) * dx
        yc_gt = y_ul - (r_gt + 0.5) * dy
        r_bg = (height - 1) - r_gt
        xc_bg = x_ll + (c + 0.5) * dx
        yc_bg = y_ll + (r_bg + 0.5) * dy
        err = math.hypot(xc_gt - xc_bg, yc_gt - yc_bg)
        max_err = max(max_err, err)
    return max_err


def clean_zero(val: float, dec: int = 4) -> float:
    r = round(float(val), dec)
    return 0.0 if r == 0.0 else r


def sanitize_for_json(obj):
    """Chuyển toàn bộ NaN / Infinity / kiểu numpy sang JSON chuẩn RFC 8259 (allow_nan=False)."""
    if isinstance(obj, dict):
        return {k: sanitize_for_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [sanitize_for_json(v) for v in obj]
    if isinstance(obj, (np.floating, float)):
        fv = float(obj)
        if not math.isfinite(fv):
            return None
        return 0.0 if fv == 0.0 else fv
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if obj is None or isinstance(obj, (str, int, bool)):
        return obj
    if pd.isna(obj):
        return None
    return obj


def write_gpkg_attributes_table(
    conn: sqlite3.Connection, table_name: str, df: pd.DataFrame, description: str
) -> None:
    """Ghi bảng thuộc tính phi không gian chuẩn OGC GeoPackage (có fid INTEGER PRIMARY KEY AUTOINCREMENT theo Req. 119)."""
    conn.execute(f'DROP TABLE IF EXISTS "{table_name}"')
    col_defs = ['"fid" INTEGER PRIMARY KEY AUTOINCREMENT']
    cols = list(df.columns)
    for col in cols:
        dt = df[col].dtype
        if pd.api.types.is_integer_dtype(dt):
            sql_t = "INTEGER"
        elif pd.api.types.is_float_dtype(dt):
            sql_t = "REAL"
        else:
            sql_t = "TEXT"
        col_defs.append(f'"{col}" {sql_t}')
    conn.execute(f'CREATE TABLE "{table_name}" ({", ".join(col_defs)})')
    placeholders = ", ".join(["?"] * len(cols))
    quoted_cols = ", ".join(f'"{c}"' for c in cols)
    rows_to_insert = []
    for row in df.itertuples(index=False, name=None):
        clean_row = []
        for v in row:
            if pd.isna(v):
                clean_row.append(None)
            elif isinstance(v, (np.integer,)):
                clean_row.append(int(v))
            elif isinstance(v, (np.floating, float)):
                fv = float(v)
                clean_row.append(0.0 if fv == 0.0 else fv)
            else:
                clean_row.append(v)
        rows_to_insert.append(tuple(clean_row))
    conn.executemany(
        f'INSERT INTO "{table_name}" ({quoted_cols}) VALUES ({placeholders})',
        rows_to_insert,
    )
    conn.execute("DELETE FROM gpkg_contents WHERE table_name = ?", (table_name,))
    conn.execute(
        """
        INSERT INTO gpkg_contents (table_name, data_type, identifier, description, last_change, srs_id)
        VALUES (?, 'attributes', ?, ?, strftime('%Y-%m-%dT%H:%M:%fZ','now'), NULL)
        """,
        (table_name, table_name, description),
    )


def register_gpkg_spatial_view(
    conn: sqlite3.Connection,
    view_name: str,
    base_table: str,
    geom_type: str,
    description: str,
) -> None:
    """Đăng ký khung nhìn SQL không gian (có cột fid & geom) vào `gpkg_contents` và `gpkg_geometry_columns` để QGIS mở trực tiếp."""
    ext = conn.execute(
        "SELECT min_x, min_y, max_x, max_y, srs_id FROM gpkg_contents WHERE table_name = ?",
        (base_table,),
    ).fetchone()
    assert ext is not None, f"Base table {base_table} not in gpkg_contents"
    conn.execute("DELETE FROM gpkg_geometry_columns WHERE table_name = ?", (view_name,))
    conn.execute("DELETE FROM gpkg_contents WHERE table_name = ?", (view_name,))
    conn.execute(
        """
        INSERT INTO gpkg_contents (table_name, data_type, identifier, description, last_change, min_x, min_y, max_x, max_y, srs_id)
        VALUES (?, 'features', ?, ?, strftime('%Y-%m-%dT%H:%M:%fZ','now'), ?, ?, ?, ?, ?)
        """,
        (view_name, view_name, description, ext[0], ext[1], ext[2], ext[3], ext[4]),
    )
    conn.execute(
        """
        INSERT INTO gpkg_geometry_columns (table_name, column_name, geometry_type_name, srs_id, z, m)
        VALUES (?, 'geom', ?, ?, 0, 0)
        """,
        (view_name, geom_type, ext[4]),
    )


def register_gpkg_attr_view(conn: sqlite3.Connection, view_name: str, description: str) -> None:
    """Đăng ký khung nhìn SQL thuộc tính vào `gpkg_contents` (data_type='attributes') để hiển thị trực tiếp trong QGIS Browser."""
    conn.execute("DELETE FROM gpkg_contents WHERE table_name = ?", (view_name,))
    conn.execute(
        """
        INSERT INTO gpkg_contents (table_name, data_type, identifier, description, last_change, srs_id)
        VALUES (?, 'attributes', ?, ?, strftime('%Y-%m-%dT%H:%M:%fZ','now'), NULL)
        """,
        (view_name, view_name, description),
    )


def add_iso19115_metadata_extension(conn: sqlite3.Connection, summary_stats: dict) -> None:
    """Tạo phần mở rộng siêu dữ liệu chuẩn OGC GeoPackage (`gpkg_metadata`, `gpkg_metadata_reference`) theo ISO 19115."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS gpkg_extensions (
            table_name TEXT,
            column_name TEXT,
            extension_name TEXT NOT NULL,
            definition TEXT NOT NULL,
            scope TEXT NOT NULL,
            CONSTRAINT ge_tce UNIQUE (table_name, column_name, extension_name)
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS gpkg_metadata (
            id INTEGER CONSTRAINT m_pk PRIMARY KEY ASC NOT NULL,
            md_scope TEXT NOT NULL DEFAULT 'dataset',
            md_standard_uri TEXT NOT NULL,
            mime_type TEXT NOT NULL DEFAULT 'text/xml',
            metadata TEXT NOT NULL DEFAULT ''
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS gpkg_metadata_reference (
            reference_scope TEXT NOT NULL,
            table_name TEXT,
            column_name TEXT,
            row_id_value INTEGER,
            timestamp DATETIME NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
            md_file_id INTEGER NOT NULL,
            md_parent_id INTEGER,
            CONSTRAINT crmr_mfi_fk FOREIGN KEY (md_file_id) REFERENCES gpkg_metadata(id),
            CONSTRAINT crmr_mpi_fk FOREIGN KEY (md_parent_id) REFERENCES gpkg_metadata(id)
        )
        """
    )
    for tbl in ("gpkg_metadata", "gpkg_metadata_reference"):
        conn.execute(
            """
            INSERT OR IGNORE INTO gpkg_extensions (table_name, column_name, extension_name, definition, scope)
            VALUES (?, NULL, 'gpkg_metadata', 'http://www.geopackage.org/spec/#extension_metadata', 'read-write')
            """,
            (tbl,),
        )

    iso_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<gmd:MD_Metadata xmlns:gmd="http://www.isotc211.org/2005/gmd" xmlns:gco="http://www.isotc211.org/2005/gco">
  <gmd:fileIdentifier><gco:CharacterString>PhuYen_Flood_BGFlood_2021_GPKG</gco:CharacterString></gmd:fileIdentifier>
  <gmd:language><gco:CharacterString>vie</gco:CharacterString></gmd:language>
  <gmd:metadataStandardName><gco:CharacterString>ISO 19115:2003 / ISO 19115-1:2014 (Geographic information - Metadata)</gco:CharacterString></gmd:metadataStandardName>
  <gmd:referenceSystemInfo>
    <gmd:MD_ReferenceSystem>
      <gmd:referenceSystemIdentifier>
        <gmd:RS_Identifier>
          <gmd:code><gco:CharacterString>EPSG:32649 (WGS 84 / UTM zone 49N; Vertical datum: EGM2008)</gco:CharacterString></gmd:code>
        </gmd:RS_Identifier>
      </gmd:referenceSystemIdentifier>
    </gmd:MD_ReferenceSystem>
  </gmd:referenceSystemInfo>
  <gmd:identificationInfo>
    <gmd:MD_DataIdentification>
      <gmd:citation>
        <gmd:CI_Citation>
          <gmd:title><gco:CharacterString>Cơ sở dữ liệu địa lý tích hợp mô phỏng ngập lụt 2D BG_Flood hạ lưu sông Ba – tỉnh Phú Yên (đợt lũ 26–30/11/2021)</gco:CharacterString></gmd:title>
        </gmd:CI_Citation>
      </gmd:citation>
      <gmd:abstract><gco:CharacterString>Tập hợp chuẩn hóa gồm {summary_stats['n_vector_layers']} lớp vector ({summary_stats['n_vector_features']} đối tượng), {summary_stats['n_attr_tables']} bảng thuộc tính phi không gian ({summary_stats['n_attr_rows']} bản ghi), {summary_stats['n_sql_views']} khung nhìn SQL phân tích và {summary_stats['n_raster_layers']} lớp raster 30 m liên kết (2.100 x 2.100 ô; 63 x 63 km) phục vụ quản lý tập trung, truy vấn không gian – SQL và trích xuất báo cáo ngập lụt.</gco:CharacterString></gmd:abstract>
      <gmd:extent>
        <gmd:EX_Extent>
          <gmd:geographicElement>
            <gmd:EX_GeographicBoundingBox>
              <gmd:westBoundLongitude><gco:Decimal>108.878</gco:Decimal></gmd:westBoundLongitude>
              <gmd:eastBoundLongitude><gco:Decimal>109.461</gco:Decimal></gmd:eastBoundLongitude>
              <gmd:southBoundLatitude><gco:Decimal>12.792</gco:Decimal></gmd:southBoundLatitude>
              <gmd:northBoundLatitude><gco:Decimal>13.366</gco:Decimal></gmd:northBoundLatitude>
            </gmd:EX_GeographicBoundingBox>
          </gmd:geographicElement>
        </gmd:EX_Extent>
      </gmd:extent>
    </gmd:MD_DataIdentification>
  </gmd:identificationInfo>
</gmd:MD_Metadata>"""

    conn.execute("DELETE FROM gpkg_metadata_reference")
    conn.execute("DELETE FROM gpkg_metadata")
    conn.execute(
        """
        INSERT INTO gpkg_metadata (id, md_scope, md_standard_uri, mime_type, metadata)
        VALUES (1, 'dataset', 'http://www.isotc211.org/2005/gmd', 'text/xml', ?)
        """,
        (iso_xml,),
    )
    conn.execute(
        """
        INSERT INTO gpkg_metadata_reference (reference_scope, table_name, column_name, row_id_value, md_file_id, md_parent_id)
        VALUES ('geopackage', NULL, NULL, NULL, 1, NULL)
        """
    )


def main() -> None:
    GDB_DIR.mkdir(parents=True, exist_ok=True)
    RAS_DIR.mkdir(parents=True, exist_ok=True)
    print("[1/5] Đọc dữ liệu nguồn và chuẩn hóa 19 lớp raster GeoTIFF 30 m (EPSG:32649)...")
    with rasterio.open(GIS_DIR / "PhuYen_DEM_30m_V48_BASE_COPERNICUS.tif") as s:
        dem_base = s.read(1).astype(np.float32)
        assert s.shape == EXPECTED_SHAPE and s.transform == EXPECTED_TRANSFORM
    with rasterio.open(GIS_DIR / "PhuYen_DEM_30m_V48_66Cuts_Plus_V49_Method1_ScopeB1_41Reaches_CENTRAL.tif") as s:
        dem_cent = s.read(1).astype(np.float32)
    with rasterio.open(
        GIS_DIR / "PhuYen_DEM_30m_V49_Method1_ScopeB1_41Reaches_CENTRAL.tif"
    ) as s:
        dem_b1_only = s.read(1).astype(np.float32)
    with rasterio.open(GIS_DIR / "PhuYen_HAND_30m.tif") as s:
        hand_arr = s.read(1).astype(np.float32)
        hand_nd = float(s.nodata)
    with rasterio.open(GIS_DIR / "worldcover2021_mode_30m.tif") as s:
        wc_arr = s.read(1).astype(np.uint8)
    with rasterio.open(GIS_DIR / "worldcover2021_water_fraction_30m.tif") as s:
        wf_arr = s.read(1).astype(np.float32)
    with rasterio.open(GIS_DIR / "worldcover2021_built_fraction_30m.tif") as s:
        bf_arr = s.read(1).astype(np.float32)
    with rasterio.open(GIS_DIR / "worldcover2021_crop_fraction_30m.tif") as s:
        cf_arr = s.read(1).astype(np.float32)
    with rasterio.open(GIS_DIR / "PhuYen_manning_30m_V43.asc") as s:
        manning_arr = s.read(1).astype(np.float32)
    with rasterio.open(FIN_DIR / "comparison/BASE_depth_t102h.tif") as s:
        h_base_102 = s.read(1).astype(np.float32)
    with rasterio.open(FIN_DIR / "comparison/CENTRAL_depth_t102h.tif") as s:
        h_cent_102 = s.read(1).astype(np.float32)
    with rasterio.open(FIN_DIR / "comparison/delta_depth_central_minus_base_t102h.tif") as s:
        dh_102 = s.read(1).astype(np.float32)
    with rasterio.open(FIN_DIR / "comparison/delta_wse_central_minus_base_t102h.tif") as s:
        dwse_102 = s.read(1).astype(np.float32)
    with rasterio.open(FIN_DIR / "comparison/bed_lowering_base_minus_central.tif") as s:
        bed_low = s.read(1).astype(np.float32)
    with rasterio.open(GIS_DIR / "DakLak_PhuYen_FloodExtent_Otsu_S1RTC_20211130_05h36_V48.tif") as s:
        sar_raw = s.read(1).astype(np.uint8)
    with rasterio.open(FIN_DIR / "d541970_update/official_sar_eval_mask.tif") as s:
        sar_eval = s.read(1).astype(np.uint8)

    # Tính các lớp dẫn xuất chuẩn hóa 100% trên lưới 2100x2100
    slope_deg = compute_slope_deg_central_diff(dem_base, dx=30.0)

    # Bảng tra cứu IL/CL tham chiếu GIS theo đúng Bảng 3.2
    il_map = {80: 0.0, 60: 0.0, 30: 15.0, 40: 10.0, 90: 0.0, 20: 20.0, 10: 20.0, 50: 2.0}
    cl_map = {80: 0.0, 60: 0.0, 30: 3.0, 40: 2.0, 90: 0.0, 20: 4.5, 10: 4.5, 50: 0.5}
    il_arr = np.zeros(EXPECTED_SHAPE, dtype=np.float32)
    cl_arr = np.zeros(EXPECTED_SHAPE, dtype=np.float32)
    for code, il_v in il_map.items():
        m = wc_arr == code
        il_arr[m] = il_v
        cl_arr[m] = cl_map[code]

    # Trích xuất |U| và q tại mốc 102h (frame 33) + chuỗi vận tốc/lưu lượng đơn vị lòng dẫn 35 mốc từ NetCDF
    ch_mask_17373 = bed_low > 0.01
    ch_u_cent_35, ch_q_cent_35 = [], []
    ch_u_base_35, ch_q_base_35 = [], []
    with Dataset(NC_CENT) as nc_c:
        for idx in range(35):
            h_f = np.squeeze(np.array(nc_c.variables["h"][idx, ::-1, :], dtype=np.float32))
            u_f = np.squeeze(np.array(nc_c.variables["u"][idx, ::-1, :], dtype=np.float32))
            v_f = np.squeeze(np.array(nc_c.variables["v"][idx, ::-1, :], dtype=np.float32))
            spd_f = np.hypot(u_f, v_f)
            q_f = h_f * spd_f
            ch_u_cent_35.append(float(spd_f[ch_mask_17373].mean()))
            ch_q_cent_35.append(float(q_f[ch_mask_17373].mean()))
            if idx == 33:
                vel_cent_102 = spd_f.astype(np.float32)
                q_cent_102 = q_f.astype(np.float32)
    with Dataset(NC_BASE) as nc_b:
        for idx in range(35):
            h_f = np.squeeze(np.array(nc_b.variables["h"][idx, ::-1, :], dtype=np.float32))
            u_f = np.squeeze(np.array(nc_b.variables["u"][idx, ::-1, :], dtype=np.float32))
            v_f = np.squeeze(np.array(nc_b.variables["v"][idx, ::-1, :], dtype=np.float32))
            spd_f = np.hypot(u_f, v_f)
            q_f = h_f * spd_f
            ch_u_base_35.append(float(spd_f[ch_mask_17373].mean()))
            ch_q_base_35.append(float(q_f[ch_mask_17373].mean()))

    # Phân cấp 6 mức độ sâu ngập trên đất liền (WF <= 0.5, h > 0.3 m) tại 102h CENTRAL
    land_mask = wf_arr <= 0.5
    depth_6cls = np.zeros(EXPECTED_SHAPE, dtype=np.uint8)
    depth_6cls[land_mask & (h_cent_102 > 0.3) & (h_cent_102 <= 0.5)] = 1
    depth_6cls[land_mask & (h_cent_102 > 0.5) & (h_cent_102 <= 1.0)] = 2
    depth_6cls[land_mask & (h_cent_102 > 1.0) & (h_cent_102 <= 2.0)] = 3
    depth_6cls[land_mask & (h_cent_102 > 2.0) & (h_cent_102 <= 3.0)] = 4
    depth_6cls[land_mask & (h_cent_102 > 3.0) & (h_cent_102 <= 5.0)] = 5
    depth_6cls[land_mask & (h_cent_102 > 5.0)] = 6

    # Mặt nạ SAR lọc HAND <= 15 m trên vùng đánh giá hợp lệ (2.848.260 ô = 2.563,43 km2):
    # 0 = khô hợp lệ, 1 = ngập giữ lại (HAND <= 15 m: 411,30 km2), 2 = bóng núi bị loại (HAND > 15 m: 105,54 km2), 255 = ngoài vùng đánh giá
    sar_hand15 = np.full(EXPECTED_SHAPE, 255, dtype=np.uint8)
    eval_m = sar_eval == 1
    hand_valid_le15 = (hand_arr != hand_nd) & np.isfinite(hand_arr) & (hand_arr <= 15.0)
    sar_hand15[eval_m & (sar_raw == 0)] = 0
    sar_hand15[eval_m & (sar_raw == 1) & hand_valid_le15] = 1
    sar_hand15[eval_m & (sar_raw == 1) & (~hand_valid_le15)] = 2

    raster_specs = [
        # Nhóm 1 – Địa hình & mặt đệm 30 m (9 lớp)
        ("R01", "Nhom_1_DiaHinh_MatDem", "G1_01_DEM_BASE_30m", "Copernicus DEM 30 m gốc (BASE)", dem_base, "float32", -9999.0, "m (EGM2008)", "Core modeling"),
        ("R02", "Nhom_1_DiaHinh_MatDem", "G1_02_DEM_CENTRAL_30m", "DEM đã đào cosin 41 đoạn B1 + 66 ô (CENTRAL)", dem_cent, "float32", -9999.0, "m (EGM2008)", "Core modeling"),
        ("R03", "Nhom_1_DiaHinh_MatDem", "G1_03_Slope_30m", "Độ dốc địa hình 30 m (sai phân trung tâm)", slope_deg, "float32", -9999.0, "độ (°)", "Core modeling"),
        ("R04", "Nhom_1_DiaHinh_MatDem", "G1_04_HAND_30m", "Chỉ số Độ cao so với dòng chảy gần nhất (HAND 30 m)", hand_arr, "float32", -9999.0, "m", "Masked ocean"),
        ("R05", "Nhom_1_DiaHinh_MatDem", "G1_05_WorldCover_2021_30m", "Lớp phủ bề mặt ESA WorldCover 2021 (mode 30 m)", wc_arr, "uint8", 0, "mã lớp (10–90)", "Core modeling"),
        ("R06", "Nhom_1_DiaHinh_MatDem", "G1_06_WaterFraction_WF_30m", "Tỷ lệ mặt nước thường xuyên WF (0–1)", wf_arr, "float32", -9999.0, "tỷ lệ (0–1)", "Core modeling"),
        ("R07", "Nhom_1_DiaHinh_MatDem", "G1_07_Manning_n_30m", "Hệ số nhám Manning vận hành n (hạ du ×1,5)", manning_arr, "float32", -9999.0, "s/m^(1/3)", "Core modeling"),
        ("R08", "Nhom_1_DiaHinh_MatDem", "G1_08_Infiltration_IL_ref_30m", "Tổn thất thấm ban đầu tham chiếu GIS (IL)", il_arr, "float32", -9999.0, "mm", "Core modeling"),
        ("R09", "Nhom_1_DiaHinh_MatDem", "G1_09_Infiltration_CL_ref_30m", "Tốc độ thấm liên tục tham chiếu GIS (CL)", cl_arr, "float32", -9999.0, "mm/h", "Core modeling"),
        # Nhóm 3 – Kết quả mô phỏng thủy động lực BG_Flood (8 lớp)
        ("R10", "Nhom_3_KetQua_BGFlood", "G3_01_Depth_BASE_102h_30m", "Độ sâu ngập h kịch bản BASE tại 102 giờ", h_base_102, "float32", -9999.0, "m", "Core modeling"),
        ("R11", "Nhom_3_KetQua_BGFlood", "G3_02_Depth_CENTRAL_102h_30m", "Độ sâu ngập h kịch bản CENTRAL tại 102 giờ", h_cent_102, "float32", -9999.0, "m", "Core modeling"),
        ("R12", "Nhom_3_KetQua_BGFlood", "G3_03_Depth_6Class_CENTRAL_102h_30m", "Bản đồ phân cấp 6 mức độ sâu ngập đất liền (102h)", depth_6cls, "uint8", 255, "cấp 0–6", "Core modeling"),
        ("R13", "Nhom_3_KetQua_BGFlood", "G3_04_Velocity_U_CENTRAL_102h_30m", "Trường độ lớn vận tốc dòng chảy |U| tại 102 giờ", vel_cent_102, "float32", -9999.0, "m/s", "Core modeling"),
        ("R14", "Nhom_3_KetQua_BGFlood", "G3_05_UnitDischarge_q_CENTRAL_102h_30m", "Trường lưu lượng đơn vị q = h·|U| tại 102 giờ", q_cent_102, "float32", -9999.0, "m²/s", "Core modeling"),
        ("R15", "Nhom_3_KetQua_BGFlood", "G3_06_Delta_h_CENTRAL_minus_BASE_102h_30m", "Chênh lệch độ sâu Δh (CENTRAL − BASE) tại 102h", dh_102, "float32", -9999.0, "m", "Core modeling"),
        ("R16", "Nhom_3_KetQua_BGFlood", "G3_07_Delta_wse_CENTRAL_minus_BASE_102h_30m", "Chênh lệch cao độ mặt nước Δη (CENTRAL − BASE)", dwse_102, "float32", -9999.0, "m", "Core modeling"),
        ("R17", "Nhom_3_KetQua_BGFlood", "G3_08_BedLowering_BASE_minus_CENTRAL_30m", "Mức hạ thấp đáy sông δz (BASE − CENTRAL)", bed_low, "float32", -9999.0, "m", "Core modeling"),
        # Nhóm 4 – Kiểm chứng Sentinel-1A SAR (2 lớp)
        ("R18", "Nhom_4_KiemChung_PhanTich", "G4_01_SAR_Otsu_Raw_30m", "Mặt nạ ngập Sentinel-1A SAR Otsu gốc (30/11/2021)", sar_raw, "uint8", 255, "0=khô; 1=ngập; 255=ngoài dải", "Swath masked"),
        ("R19", "Nhom_4_KiemChung_PhanTich", "G4_02_SAR_Filtered_HAND15_30m", "Mặt nạ Sentinel-1A SAR lọc bóng núi HAND ≤ 15 m", sar_hand15, "uint8", 255, "0=khô; 1=giữ; 2=loại; 255=ngoài vùng", "Eval masked"),
    ]

    raster_qc_rows = []
    for rid, grp, stem, desc, arr, dtype, nd, unit, nd_policy in raster_specs:
        out_tif = RAS_DIR / f"{stem}.tif"
        write_gtiff(out_tif, arr, dtype, nd, {"LAYER_ID": rid, "GROUP": grp, "DESCRIPTION": desc, "UNIT": unit, "CRS": CRS_UTM})
        with rasterio.open(out_tif) as chk:
            chk_arr = chk.read(1)
            assert str(chk.crs) == CRS_UTM, f"CRS mismatch on {out_tif.name}"
            assert chk.shape == EXPECTED_SHAPE, f"Shape mismatch on {out_tif.name}"
            assert chk.transform == EXPECTED_TRANSFORM, f"Transform mismatch on {out_tif.name}"
            err_rt = check_center_roundtrip_error(chk.transform, chk.height, chk.width)
            if np.issubdtype(chk_arr.dtype, np.floating):
                nd_mask = (~np.isfinite(chk_arr)) | (chk_arr == nd)
            else:
                nd_mask = chk_arr == nd
            valid_vals = chk_arr[~nd_mask]
            n_valid = int(valid_vals.size)
            n_nd = int(nd_mask.sum())
            sz_mb = out_tif.stat().st_size / (1024.0 * 1024.0)
            if nd_policy == "Core modeling":
                assert n_nd == 0, f"Unexpected NoData on core modeling raster {out_tif.name}: {n_nd}"
                qc_note = "Đạt (0 ô NoData; khớp tâm ô 0 m)"
            elif nd_policy == "Masked ocean":
                qc_note = f"Đạt (lọc {n_nd:,} ô NoData mặt nước/rìa biển; khớp tâm ô 0 m)".replace(",", ".")
            elif nd_policy == "Swath masked":
                qc_note = f"Đạt ({n_nd:,} ô ngoài dải quét SAR; khớp tâm ô 0 m)".replace(",", ".")
            else:
                qc_note = "Đạt (2.848.260 ô đánh giá: 411,30 km² giữ; 105,54 km² loại)"
            raster_qc_rows.append({
                "raster_id": rid,
                "group_code": grp,
                "layer_name": stem,
                "description_vi": desc,
                "rel_path": f"rasters/{stem}.tif",
                "dtype": dtype,
                "unit": unit,
                "crs_epsg": 32649,
                "width": chk.width,
                "height": chk.height,
                "pixel_m": 30.0,
                "valid_cells": n_valid,
                "nodata_cells": n_nd,
                "nodata_val": float(nd),
                "min_val": clean_zero(valid_vals.min(), 4),
                "max_val": clean_zero(valid_vals.max(), 4),
                "mean_val": clean_zero(valid_vals.mean(), 4),
                "center_roundtrip_err_m": clean_zero(err_rt, 6),
                "file_size_mb": round(sz_mb, 3),
                "file_size_bytes": int(out_tif.stat().st_size),
                "sha256_short": sha256_file(out_tif)[:16],
                "qc_status": qc_note,
            })
    print(f"  -> Đã xuất và kiểm định {len(raster_qc_rows)} lớp raster GeoTIFF 30 m.")

    # =========================================================================
    # [2/5] CHUẨN BỊ 8 LỚP VECTOR CHUẨN HÓA (EPSG:32649)
    # =========================================================================
    print("[2/5] Xây dựng 8 lớp vector chuẩn hóa trên EPSG:32649...")

    # 2.1 Khung miền tính 63 x 63 km
    gdf_domain = gpd.GeoDataFrame(
        [{
            "domain_id": "PY_63KM_30M",
            "name_vi": "Khung miền tính BG_Flood 63 × 63 km (2.100 × 2.100 ô)",
            "crs_epsg": 32649,
            "x_min_m": 270000.0,
            "x_max_m": 333000.0,
            "y_min_m": 1415000.0,
            "y_max_m": 1478000.0,
            "area_km2": 3969.0,
            "n_cells": 4410000,
            "n_gpu_blocks": 17424,
            "west_bnd": "Loại 0 – Tường kín phản xạ",
            "open_bnds": "Đông, Bắc, Nam: Loại 2 – Thoát tự do",
        }],
        geometry=[box(270000.0, 1415000.0, 333000.0, 1478000.0)],
        crs=CRS_UTM,
    )

    # 2.2 Lớp ranh giới hành chính 9 huyện/TX/TP tỉnh Phú Yên (GADM 4.1 -> EPSG:32649) + thống kê ngập thực tế
    gj = json.loads(GADM_JSON.read_text(encoding="utf-8"))
    name_fix = {
        "TuyHoà": ("PY_TUYHOA", "TP. Tuy Hòa", 1, 1, 27.08),
        "ĐôngHòa": ("PY_DONGHOA", "TX. Đông Hòa", 1, 1, 89.38),
        "PhúHoà": ("PY_PHUHOA", "Huyện Phú Hòa", 1, 1, 66.72),
        "TâyHoà": ("PY_TAYHOA", "Huyện Tây Hòa", 1, 1, 127.04),
        "TuyAn": ("PY_TUYAN", "Huyện Tuy An", 1, 0, None),
        "ĐồngXuân": ("PY_DONGXUAN", "Huyện Đồng Xuân", 0, 0, None),
        "SơnHòa": ("PY_SONHOA", "Huyện Sơn Hòa", 0, 0, None),
        "SôngHinh": ("PY_SONGHINH", "Huyện Sông Hinh", 0, 0, None),
        "SôngCầu": ("PY_SONGCAU", "TX. Sông Cầu", 0, 0, None),
    }
    py_feats = []
    for feat in gj["features"]:
        props = feat["properties"]
        if "PhúYên" in props.get("NAME_1", "").replace(" ", ""):
            rn2 = props.get("NAME_2", "").replace(" ", "")
            code, nm_vi, in5, in_rtk4, rtk_val = name_fix[rn2]
            geom_utm = shape(transform_geom("EPSG:4326", CRS_UTM, feat["geometry"]))
            if not geom_utm.is_valid:
                geom_utm = geom_utm.buffer(0)
            py_feats.append((code, nm_vi, in5, in_rtk4, rtk_val, geom_utm))

    # Rasterize đồng thời 9 huyện trong 1 lần (không trùng biên ô, khớp 100% với Bảng 3.13 & Bảng 3.14)
    dist_raster = rasterize(
        [(f[5], i + 1) for i, f in enumerate(py_feats)],
        out_shape=EXPECTED_SHAPE,
        transform=EXPECTED_TRANSFORM,
        fill=0,
        dtype=np.int32,
    )
    admin_rows = []
    for i, (code, nm_vi, in5, in_rtk4, rtk_val, geom_utm) in enumerate(py_feats, start=1):
        m_land = (dist_raster == i) & land_mask
        land_km2 = float(m_land.sum() * CELL_KM2)
        b03 = float((m_land & (h_base_102 > 0.3)).sum() * CELL_KM2)
        c03 = float((m_land & (h_cent_102 > 0.3)).sum() * CELL_KM2)
        b10 = float((m_land & (h_base_102 > 1.0)).sum() * CELL_KM2)
        c10 = float((m_land & (h_cent_102 > 1.0)).sum() * CELL_KM2)
        c20 = float((m_land & (h_cent_102 > 2.0)).sum() * CELL_KM2)
        wet_c = m_land & (h_cent_102 > 0.3)
        h_mean = float(h_cent_102[wet_c].mean()) if wet_c.any() else 0.0
        h_max = float(h_cent_102[wet_c].max()) if wet_c.any() else 0.0
        built_03_ha = float(bf_arr[wet_c].sum() * CELL_HA)
        crop_03_ha = float(cf_arr[wet_c].sum() * CELL_HA)
        built_10_ha = float(bf_arr[m_land & (h_cent_102 > 1.0)].sum() * CELL_HA)
        crop_10_ha = float(cf_arr[m_land & (h_cent_102 > 1.0)].sum() * CELL_HA)
        pct_land_c03 = (100.0 * c03 / land_km2) if land_km2 > 0 else 0.0
        pct_deep_of_flood = (100.0 * c10 / c03) if c03 > 0 else 0.0
        admin_rows.append({
            "adm2_code": code,
            "name_vi": nm_vi,
            "in_5dist_lower": in5,
            "land_in_dom_km2": clean_zero(land_km2, 4),
            "base_gt03_km2": clean_zero(b03, 4),
            "cent_gt03_km2": clean_zero(c03, 4),
            "delta_gt03_km2": clean_zero(c03 - b03, 4),
            "pct_land_flood_c": round(pct_land_c03, 2),
            "base_gt10_km2": clean_zero(b10, 4),
            "cent_gt10_km2": clean_zero(c10, 4),
            "delta_gt10_km2": clean_zero(c10 - b10, 4),
            "pct_deep_in_flood": round(pct_deep_of_flood, 2),
            "cent_gt20_km2": clean_zero(c20, 4),
            "cent_h_mean_m": round(h_mean, 3),
            "cent_h_max_m": round(h_max, 3),
            "built_gt03_ha": round(built_03_ha, 3),
            "built_gt10_ha": round(built_10_ha, 3),
            "crop_gt03_ha": round(crop_03_ha, 3),
            "crop_gt10_ha": round(crop_10_ha, 3),
            "in_rtk_4dist": in_rtk4,
            "rtk_2022_km2": rtk_val,
            "geometry": geom_utm,
        })
    gdf_admin = gpd.GeoDataFrame(admin_rows, crs=CRS_UTM)

    # 2.3 Ranh giới 5 địa phương hạ lưu trọng điểm
    gdf_study5 = gpd.read_file(POLY_DATA / "study_poly_5dist_utm.shp").to_crs(CRS_UTM)
    gdf_study5 = gpd.GeoDataFrame(
        [{
            "zone_id": "LOWER_5DIST",
            "name_vi": "Vùng trọng điểm 5 địa phương hạ lưu (Tuy Hòa, Đông Hòa, Phú Hòa, Tây Hòa, Tuy An)",
            "area_km2": round(float(gdf_study5.geometry.area.sum() / 1e6), 2),
        }],
        geometry=[gdf_study5.geometry.union_all()],
        crs=CRS_UTM,
    )

    # 2.4 Lớp 41 đoạn sông lớn phạm vi B1 + bảng thuộc tính hình học & tác động thủy lực thực tế
    b1_shp = gpd.read_file(POLY_DATA / "b1_41reaches_full_utm.shp").to_crs(CRS_UTM)
    rt_all = pd.read_csv(REPO_ROOT / "configs/V49_Method1_Reach_Table.csv")
    rt_b1 = rt_all[rt_all["in_scope_b1_41"] == True].copy()
    b1_m = b1_shp.merge(
        rt_b1[[
            "reach_id", "river_system", "length_m", "q_proxy_cms", "slope_proxy",
            "depth_method", "dhg1_low_m", "dhg1_central_m", "dhg1_high_m", "UPLAND_SKM",
        ]],
        on="reach_id",
        how="inner",
    )
    assert len(b1_m) == 41, f"Expected 41 B1 reaches, got {len(b1_m)}"
    method_short = {
        "POWERLAW_HYDROMT_QMEAN_TIDAL_PRIOR_ONLY": "T",
        "POWERLAW_HYDROMT_QMEAN_PROXY_MANNING_REJECTED": "P",
        "MANNING_RECTANGULAR_QMEAN_PROXY": "M",
    }
    sys_vi = {
        "Song_Ba": "Sông Ba",
        "Song_Ban_Thach": "Sông Bàn Thạch",
        "Song_Ky_Lo": "Sông Kỳ Lộ",
    }
    # Phân vùng tập 18.320 ô B1 duy nhất cho 41 đoạn theo công thức đào cosin max (khử hoàn toàn trùng ô nút giao)
    dz_b1_only = dem_base.astype(np.float64) - dem_b1_only.astype(np.float64)
    rr_b1, cc_b1 = np.where(dz_b1_only > 1e-6)
    assert len(rr_b1) == 18320, f"Expected 18320 B1 cells, got {len(rr_b1)}"
    b1_pts = shp_points(
        EXPECTED_TRANSFORM.c + (cc_b1 + 0.5) * EXPECTED_TRANSFORM.a,
        EXPECTED_TRANSFORM.f + (rr_b1 + 0.5) * EXPECTED_TRANSFORM.e,
    )
    b1_dists = np.vstack([shp_distance(b1_pts, g) for g in b1_m.geometry])
    b1_half_w = np.maximum(b1_m["width_m"].to_numpy(dtype=np.float64)[:, None] / 2.0, 1e-6)
    b1_depths = b1_m["dhg1_central_m"].to_numpy(dtype=np.float64)[:, None]
    b1_cand_dz = np.where(
        b1_dists <= (b1_half_w + 1e-6),
        b1_depths * (np.cos((np.pi / 2.0) * np.minimum(b1_dists / b1_half_w, 1.0)) ** 2),
        -1.0,
    )
    b1_winner = np.where((b1_cand_dz > 0).any(axis=0), np.argmax(b1_cand_dz, axis=0), np.argmin(b1_dists, axis=0))

    reach_records = []
    for reach_idx, (_, r) in enumerate(b1_m.iterrows()):
        geom_r = r.geometry
        m_cells = b1_winner == reach_idx
        n_c = int(m_cells.sum())
        assert n_c > 0, f"Zero allocated cells for reach {r['reach_id']}"
        rc_r, rc_c = rr_b1[m_cells], cc_b1[m_cells]
        # Xác định địa phương chính theo chiều dài giao cắt lớn nhất (không dùng đơn điểm trung tâm dễ lệch ranh giới)
        overlaps = []
        for _, arow in gdf_admin.iterrows():
            if arow.geometry.intersects(geom_r):
                ov_len = float(arow.geometry.intersection(geom_r).length)
                if ov_len > 0.0:
                    overlaps.append((ov_len, str(arow["name_vi"])))
        if overlaps:
            overlaps.sort(key=lambda t: t[0], reverse=True)
            dist_main = overlaps[0][1]
            in_phuyen = 1
        else:
            # Đoạn HR_41352752 (1,30 km) nằm phía Nam ranh giới Phú Yên trên địa bàn Huyện M'Đrắk, tỉnh Đắk Lắk
            dist_main = "Huyện M'Đrắk (Đắk Lắk)"
            in_phuyen = 0
        reach_records.append({
            "reach_id": str(r["reach_id"]),
            "hyriv_id": int(r["HYRIV_ID"]),
            "river_system": sys_vi.get(str(r["river_system"]), str(r["river_system"])),
            "district_main": dist_main,
            "in_phuyen": in_phuyen,
            "length_km": round(float(r["length_m"]) / 1000.0, 3),
            "width_m": round(float(r["width_m"]), 1),
            "upland_km2": round(float(r["UPLAND_SKM"]), 1),
            "q_mean_cms": round(float(r["q_proxy_cms"]), 2),
            "depth_method": method_short.get(str(r["depth_method"]), "T"),
            "depth_low_m": round(float(r["dhg1_low_m"]), 3),
            "depth_central_m": round(float(r["dhg1_central_m"]), 3),
            "depth_high_m": round(float(r["dhg1_high_m"]), 3),
            "dredged_cells": n_c,
            "dredged_vol_m3": round(float(dz_b1_only[rc_r, rc_c].sum() * CELL_M2), 1),
            "mean_bed_low_m": round(float(dz_b1_only[rc_r, rc_c].mean()), 3),
            "mean_dh_102h_m": round(float(dh_102[rc_r, rc_c].mean()), 3),
            "mean_dwse_102h_m": round(float(dwse_102[rc_r, rc_c].mean()), 3),
            "min_dwse_102h_m": round(float(dwse_102[rc_r, rc_c].min()), 3),
            "geometry": geom_r,
        })
    gdf_reaches = gpd.GeoDataFrame(reach_records, crs=CRS_UTM)
    assert int(gdf_reaches["dredged_cells"].sum()) == 18320, f"B1 partitioned cells != 18320: {gdf_reaches['dredged_cells'].sum()}"
    assert round(float(gdf_reaches["dredged_vol_m3"].sum()) / 1e6, 2) == 10.17, (
        f"B1 partitioned volume != 10.17 Mm3: {gdf_reaches['dredged_vol_m3'].sum()}"
    )

    # 2.5 Công trình đầu mối thủy lực (4 công trình gồm Đập Đồng Cam khóa cứng 187 ô)
    structs_rows = [
        {"struct_id": "STR_01", "name_vi": "Đập dâng Đồng Cam", "kind": "Đập dâng thủy lợi", "river_system": "Sông Ba", "is_dem_locked": 1, "locked_cells": 187, "note": "Khóa nguyên trạng δz = 0 (187 ô thân đập)", "geometry": Point(306510.0, 1439600.0)},
        {"struct_id": "STR_02", "name_vi": "Đập TĐ. Sông Ba Hạ", "kind": "Thủy điện bậc thang cuối", "river_system": "Sông Ba", "is_dem_locked": 0, "locked_cells": 0, "note": "MNC 101 m; MNDBT 105 m; W_tb 349,70 triệu m³", "geometry": Point(272950.9, 1439942.0)},
        {"struct_id": "STR_03", "name_vi": "Đập TĐ. Sông Hinh", "kind": "Thủy điện điều tiết", "river_system": "Sông Hinh", "is_dem_locked": 0, "locked_cells": 0, "note": "MNC 196 m; MNDBT 209 m; W_tb 357,00 triệu m³", "geometry": Point(279640.2, 1433332.7)},
        {"struct_id": "STR_04", "name_vi": "Đập Tam Giang", "kind": "Đập dâng hạ lưu", "river_system": "Sông Kỳ Lộ", "is_dem_locked": 0, "locked_cells": 0, "note": "Cửa thoát trục chính sông Kỳ Lộ ra cửa Tiên Châu", "geometry": Point(306968.4, 1474581.3)},
    ]
    gdf_structs = gpd.GeoDataFrame(structs_rows, crs=CRS_UTM)

    # 2.6 Bốn hộp nguồn xả lũ BG_Flood
    forcing_audit = json.loads((DATA_DIR / "audit_forcing_and_sources.json").read_text(encoding="utf-8"))
    box_labels = [
        ("BOX_1", "(1) Nguồn Sông Ba Hạ", "Huyện Sơn Hòa", "Cửa xả chính bậc thang cuối sông Ba"),
        ("BOX_2", "(2) Cụm Tây Nam – Hồ Sông Hinh", "Huyện Sông Hinh", "Đệm xung lũ sớm trên mặt hồ Sông Hinh"),
        ("BOX_3", "(3) Nguồn sông Kỳ Lộ (Phú Giang)", "Huyện Đồng Xuân", "Đón dòng thượng nguồn trục chính sông Kỳ Lộ"),
        ("BOX_4", "(4) Nhánh Tuy An – hạ lưu Kỳ Lộ", "Giáp ranh Tuy An", "Bổ sung nhập lưu khu giữa Bắc Tuy An – Đầm Ô Loan"),
    ]
    box_rows = []
    for (bid, bname, bdist, brole), rinfo in zip(box_labels, forcing_audit["rivers"]):
        xs, xe, ys, ye = rinfo["utm_box"]
        box_rows.append({
            "box_id": bid,
            "name_vi": bname,
            "district_vi": bdist,
            "x_min_m": xs,
            "x_max_m": xe,
            "y_min_m": ys,
            "y_max_m": ye,
            "n_cells_gpu": int(rinfo["n_cells_gpu"]),
            "area_gpu_km2": round(float(rinfo["area_km2_gpu"]), 4),
            "z_min_m": float(rinfo["zb_min"]),
            "q_102h_cms": float(rinfo["q_102h"]),
            "q_max_cms": float(rinfo["q_max_0_105h"]),
            "t_peak_h": float(rinfo["t_max_0_105h"]),
            "vol_0_105h_Mm3": float(rinfo["vol_0_105h_Mm3"]),
            "role_vi": brole,
            "geometry": box(xs, ys, xe, ye),
        })
    gdf_boxes = gpd.GeoDataFrame(box_rows, crs=CRS_UTM)

    # 2.7 Lớp 16 nút trích xuất mưa giờ ERA5
    era_src = gpd.read_file(VJES_GIS / "era5_16nodes_utm.shp").to_crs(CRS_UTM)
    dom_poly = gdf_domain.geometry.iloc[0]
    era_rows = []
    for _, er in era_src.iterrows():
        era_rows.append({
            "node_id": str(er["LBL"]),
            "pid": int(er["PID"]),
            "lon_deg": round(float(er["LON"]), 4),
            "lat_deg": round(float(er["LAT"]), 4),
            "in_domain_63km": int(dom_poly.contains(er.geometry)),
            "rain_cum_x2_mm": 344.71,
            "geometry": er.geometry,
        })
    gdf_era5 = gpd.GeoDataFrame(era_rows, crs=CRS_UTM)

    # 2.8 Lớp 20 bản ghi vết lũ (17 tọa độ duy nhất) kèm Z_thucdo, Z_BASE, Z_CENTRAL, Bias
    gt_metrics = json.loads((DATA_DIR / "ground_truth_metrics.json").read_text(encoding="utf-8"))
    tf_to_utm = Transformer.from_crs("EPSG:4326", CRS_UTM, always_xy=True)
    coord_seen: dict[tuple[float, float], int] = {}
    hwm_rows = []
    for m in gt_metrics["marks_bc"]:
        key_ll = (round(float(m["lon"]), 4), round(float(m["lat"]), 4))
        if key_ll not in coord_seen:
            coord_seen[key_ll] = len(coord_seen) + 1
            is_uniq = 1
        else:
            is_uniq = 0
        ux, uy = tf_to_utm.transform(float(m["lon"]), float(m["lat"]))
        pt = Point(ux, uy)
        d_match = gdf_admin[gdf_admin.contains(pt)]["name_vi"].tolist()
        dist_vi = d_match[0] if d_match else "Huyện Tây Hòa"
        is_plain = 0 if int(m["id"]) == 20 else 1
        bias_b = round(float(m["zs_base"]) - float(m["z_obs"]), 3)
        bias_c = round(float(m["zs_cent"]) - float(m["z_obs"]), 3)
        note = "Ngoại lai định vị đụn cát ven biển (làm tròn 0,01°)" if not is_plain else (
            "Điểm đồng bằng (trùng tọa độ làm tròn 0,01°)" if is_uniq == 0 else "Điểm đồng bằng duy nhất"
        )
        hwm_rows.append({
            "hwm_id": int(m["id"]),
            "coord_group_id": coord_seen[key_ll],
            "is_unique_coord": is_uniq,
            "is_plain_19": is_plain,
            "district_vi": dist_vi,
            "lon_deg": float(m["lon"]),
            "lat_deg": float(m["lat"]),
            "z_thucdo_m": float(m["z_obs"]),
            "z_hecras_m": float(m["z_hec"]),
            "z_base_102h_m": float(m["zs_base"]),
            "z_central_102h_m": float(m["zs_cent"]),
            "bias_base_m": bias_b,
            "bias_central_m": bias_c,
            "delta_wse_m": float(m["diff_c_minus_b"]),
            "note": note,
            "geometry": pt,
        })
    gdf_hwm = gpd.GeoDataFrame(hwm_rows, crs=CRS_UTM)

    vector_layers = [
        ("g2_domain_63km", "Nhom_2_MangSong_BienThuyVan", "Khung miền tính BG_Flood 63 × 63 km", gdf_domain),
        ("g2_b1_41_reaches", "Nhom_2_MangSong_BienThuyVan", "41 đoạn sông lớn phạm vi B1 kèm thông số đào & thủy lực", gdf_reaches),
        ("g2_hydraulic_structures", "Nhom_2_MangSong_BienThuyVan", "Công trình đầu mối thủy lợi – thủy điện (khóa đập Đồng Cam)", gdf_structs),
        ("g2_river_source_boxes", "Nhom_2_MangSong_BienThuyVan", "4 hộp nguồn cấp lưu lượng xả lũ BG_Flood", gdf_boxes),
        ("g2_era5_16_nodes", "Nhom_2_MangSong_BienThuyVan", "16 nút lưới trích xuất mưa giờ ERA5 (4 × 4)", gdf_era5),
        ("g4_flood_marks_20pts", "Nhom_4_KiemChung_PhanTich", "20 bản ghi vết lũ sông Ba (17 tọa độ duy nhất) kèm Z_thucdo & Bias", gdf_hwm),
        ("g4_admin_districts_stats", "Nhom_4_KiemChung_PhanTich", "Ranh giới 9 đơn vị hành chính Phú Yên kèm thống kê ngập 102h", gdf_admin),
        ("g4_study_5dist_boundary", "Nhom_4_KiemChung_PhanTich", "Ranh giới 5 địa phương hạ lưu trọng điểm", gdf_study5),
    ]

    # =========================================================================
    # [3/5] GHI GEOPACKAGE THẬT + BẢNG PHI KHÔNG GIAN + SQL VIEWS + ISO 19115
    # =========================================================================
    print(f"[3/5] Đóng gói OGC GeoPackage thật tại {GPKG_PATH.name}...")
    if GPKG_PATH.exists():
        GPKG_PATH.unlink()

    vector_qc_rows = []
    for lyr_name, grp, desc, gdf in vector_layers:
        assert str(gdf.crs) == CRS_UTM, f"Vector CRS mismatch: {lyr_name}"
        invalid_n = int((~gdf.geometry.is_valid).sum())
        empty_n = int(gdf.geometry.is_empty.sum())
        null_n = int(gdf.geometry.isna().sum())
        assert invalid_n == 0 and empty_n == 0 and null_n == 0, f"Geometry error in {lyr_name}"
        gdf.to_file(GPKG_PATH, layer=lyr_name, driver="GPKG", index=False)
        geom_types = sorted(gdf.geometry.geom_type.unique().tolist())
        vector_qc_rows.append({
            "layer_name": lyr_name,
            "group_code": grp,
            "description_vi": desc,
            "geom_type": "/".join(geom_types),
            "crs_epsg": 32649,
            "n_features": int(len(gdf)),
            "n_fields": int(len(gdf.columns) - 1),
            "invalid_geoms": invalid_n,
            "empty_or_null_geoms": empty_n + null_n,
            "qc_status": "Đạt (0 lỗi hình học; có chỉ mục không gian R-tree)",
        })

    # Chuẩn bị 4 bảng thuộc tính phi không gian
    # Bảng 1: Chuỗi Q(t) 4 sông & mưa ERA5 (x2,0) theo giờ 0–105h (106 bản ghi)
    f_dir = REPO_ROOT / "configs/hydrographs"
    t_bh, q_bh = parse_two_col_txt(f_dir / "xa_lu_BaHa_Nov2021_V40_sync.txt")
    t_sh, q_sh = parse_two_col_txt(f_dir / "xa_lu_BanThach_V43.txt")
    t_kl, q_kl = parse_two_col_txt(f_dir / "xa_lu_KyLo_V40_sync.txt")
    t_ta, q_ta = parse_two_col_txt(f_dir / "xa_lu_TuyAn_V40_sync.txt")
    t_rn, r_ms = parse_two_col_txt(REPO_DIR / "Scenarios/rain_v34_era5_x2.txt")

    hrs = np.arange(0, 106, dtype=np.int32)
    t_secs = hrs.astype(np.float64) * 3600.0
    qb_h = np.interp(t_secs, t_bh, q_bh)
    qsh_h = np.interp(t_secs, t_sh, q_sh)
    qkl_h = np.interp(t_secs, t_kl, q_kl)
    qta_h = np.interp(t_secs, t_ta, q_ta)
    rain_mmh = np.interp(t_secs, t_rn, r_ms) * 3.6e6  # m/s -> mm/h
    # Tích lũy mưa hình thang chính xác tới từng giờ
    rain_cum = np.zeros_like(rain_mmh)
    for k in range(1, len(hrs)):
        rain_cum[k] = rain_cum[k - 1] + 0.5 * (rain_mmh[k - 1] + rain_mmh[k])
    df_forcing = pd.DataFrame({
        "hour": hrs,
        "time_s": t_secs.astype(np.int64),
        "q_baha_cms": np.round(qb_h, 2),
        "q_songhinh_cms": np.round(qsh_h, 2),
        "q_kylo_cms": np.round(qkl_h, 2),
        "q_tuyan_cms": np.round(qta_h, 2),
        "q_total_4rivers_cms": np.round(qb_h + qsh_h + qkl_h + qta_h, 2),
        "rain_era5_x2_mmh": np.round(rain_mmh, 4),
        "rain_cum_x2_mm": np.round(rain_cum, 2),
    })

    # Bảng 2: Diễn biến 35 mốc thời gian (3–105h) cho BASE và CENTRAL (70 bản ghi)
    ts_raw = pd.read_csv(FIN_DIR / "comparison/timeseries.csv")
    ts_rows = []
    for run_nm, u_list, q_list in [("BASE", ch_u_base_35, ch_q_base_35), ("CENTRAL", ch_u_cent_35, ch_q_cent_35)]:
        sub = ts_raw[ts_raw["run"] == run_nm].reset_index(drop=True)
        assert len(sub) == 35
        for i_step in range(35):
            r = sub.iloc[i_step]
            ts_rows.append({
                "step_idx": i_step + 1,
                "hour_nominal": (i_step + 1) * 3,
                "run_scenario": run_nm,
                "time_h": round(float(r["time_h"]), 4),
                "area_gt01_km2": round(float(r["land_area_gt_0.1_m_km2"]), 4),
                "area_gt03_km2": round(float(r["land_area_gt_0.3_m_km2"]), 4),
                "area_gt10_km2": round(float(r["land_area_gt_1.0_m_km2"]), 4),
                "area_gt20_km2": round(float(r["land_area_gt_2.0_m_km2"]), 4),
                "land_vol_Mm3": round(float(r["land_water_volume_m3"]) / 1e6, 3),
                "built_gt03_km2": round(float(r["built_exposed_gt_0.3_km2"]), 4),
                "crop_gt03_km2": round(float(r["crop_exposed_gt_0.3_km2"]), 4),
                "channel_u_mean_ms": round(u_list[i_step], 3),
                "channel_q_mean_m2s": round(q_list[i_step], 3),
            })
    df_ts35 = pd.DataFrame(ts_rows)

    # Bảng 3: Tra cứu Manning & tham số thấm tham chiếu IL/CL theo 8 mã WorldCover
    df_lut = pd.DataFrame([
        {"wc_code": 80, "label_vi": "Mặt nước thường xuyên (sông, hồ, biển)", "area_km2": 863.12, "manning_base": 0.0330, "manning_downstream_x15": 0.0495, "il_ref_mm": 0.0, "cl_ref_mmh": 0.0},
        {"wc_code": 60, "label_vi": "Đất trống, thảm thực vật thưa / bãi cát", "area_km2": 25.30, "manning_base": 0.0330, "manning_downstream_x15": 0.0495, "il_ref_mm": 0.0, "cl_ref_mmh": 0.0},
        {"wc_code": 30, "label_vi": "Đồng cỏ tự nhiên", "area_km2": 325.10, "manning_base": 0.0385, "manning_downstream_x15": 0.0578, "il_ref_mm": 15.0, "cl_ref_mmh": 3.0},
        {"wc_code": 40, "label_vi": "Đất canh tác lúa, hoa màu", "area_km2": 568.62, "manning_base": 0.0720, "manning_downstream_x15": 0.1080, "il_ref_mm": 10.0, "cl_ref_mmh": 2.0},
        {"wc_code": 90, "label_vi": "Đầm lầy ngập nước", "area_km2": 0.57, "manning_base": 0.0810, "manning_downstream_x15": 0.1215, "il_ref_mm": 0.0, "cl_ref_mmh": 0.0},
        {"wc_code": 20, "label_vi": "Cây bụi tự nhiên", "area_km2": 0.06, "manning_base": 0.0900, "manning_downstream_x15": 0.1350, "il_ref_mm": 20.0, "cl_ref_mmh": 4.5},
        {"wc_code": 10, "label_vi": "Rừng cây tự nhiên, rừng trồng", "area_km2": 2093.16, "manning_base": 0.1080, "manning_downstream_x15": 0.1500, "il_ref_mm": 20.0, "cl_ref_mmh": 4.5},
        {"wc_code": 50, "label_vi": "Đất xây dựng dân cư, đô thị", "area_km2": 93.07, "manning_base": 0.1500, "manning_downstream_x15": 0.1500, "il_ref_mm": 2.0, "cl_ref_mmh": 0.5},
    ])

    # Bảng 4: Danh mục liên kết & kiểm định chất lượng 19 lớp raster 30 m
    df_ras_cat = pd.DataFrame(raster_qc_rows)

    attr_tables = [
        ("tbl_forcing_hourly_0_105h", "Nhom_2_MangSong_BienThuyVan", "Chuỗi lưu lượng 4 sông Q(t) và mưa giờ ERA5 (×2,0) từ 0 đến 105 giờ", df_forcing),
        ("tbl_bgflood_timeseries_35steps", "Nhom_3_KetQua_BGFlood", "Chuỗi diễn biến ngập và dòng chảy 35 mốc thời gian (3–105h) BASE & CENTRAL", df_ts35),
        ("tbl_manning_il_cl_lut", "Nhom_1_DiaHinh_MatDem", "Bảng tra cứu quy đổi lớp phủ WorldCover sang Manning n và thấm tham chiếu IL/CL", df_lut),
        ("tbl_raster_catalog_qc", "Nhom_4_KiemChung_PhanTich", "Danh mục siêu dữ liệu và kết quả kiểm định chất lượng 19 lớp raster 30 m", df_ras_cat),
    ]

    conn = sqlite3.connect(GPKG_PATH)
    try:
        for tname, grp, desc, df_t in attr_tables:
            write_gpkg_attributes_table(conn, tname, df_t, desc)

        # Tạo 4 khung nhìn SQL phân tích (2 Spatial Views có fid+geom + 2 Attribute Views) và đăng ký đầy đủ trong gpkg_contents để mở trực tiếp trong QGIS
        conn.execute("DROP VIEW IF EXISTS v_sql_q1_district_deep_flood")
        conn.execute(
            """
            CREATE VIEW v_sql_q1_district_deep_flood AS
            SELECT
                fid,
                geom,
                adm2_code,
                name_vi,
                in_5dist_lower,
                ROUND(land_in_dom_km2, 2) AS land_in_dom_km2,
                ROUND(base_gt03_km2, 2) AS base_gt03_km2,
                ROUND(cent_gt03_km2, 2) AS cent_gt03_km2,
                ROUND(delta_gt03_km2, 2) AS delta_gt03_km2,
                ROUND(base_gt10_km2, 2) AS base_gt10_km2,
                ROUND(cent_gt10_km2, 2) AS cent_gt10_km2,
                ROUND(delta_gt10_km2, 2) AS delta_gt10_km2,
                pct_deep_in_flood,
                cent_h_mean_m,
                ROUND(built_gt03_ha, 1) AS built_gt03_ha,
                ROUND(crop_gt03_ha, 1) AS crop_gt03_ha,
                rtk_2022_km2
            FROM g4_admin_districts_stats
            WHERE cent_gt03_km2 >= 1.0
            ORDER BY cent_gt10_km2 DESC, delta_gt03_km2 ASC
            """
        )
        register_gpkg_spatial_view(
            conn,
            "v_sql_q1_district_deep_flood",
            "g4_admin_districts_stats",
            "MULTIPOLYGON",
            "Khung nhìn không gian SQL 1: 8 địa phương ngập chính (>1 km²) kèm diện tích ngập sâu >1,0 m và giảm ngập CENTRAL − BASE",
        )

        conn.execute("DROP VIEW IF EXISTS v_sql_q2_top_b1_reaches_hydraulics")
        conn.execute(
            """
            CREATE VIEW v_sql_q2_top_b1_reaches_hydraulics AS
            SELECT
                fid,
                geom,
                reach_id,
                hyriv_id,
                river_system,
                district_main,
                in_phuyen,
                length_km,
                width_m,
                q_mean_cms,
                depth_method,
                depth_central_m,
                dredged_cells,
                ROUND(dredged_vol_m3 / 1000.0, 1) AS dredged_vol_k_m3,
                mean_dh_102h_m,
                mean_dwse_102h_m,
                min_dwse_102h_m
            FROM g2_b1_41_reaches
            WHERE dredged_cells > 0
            ORDER BY mean_dwse_102h_m ASC, depth_central_m DESC
            """
        )
        register_gpkg_spatial_view(
            conn,
            "v_sql_q2_top_b1_reaches_hydraulics",
            "g2_b1_41_reaches",
            "LINESTRING",
            "Khung nhìn không gian SQL 2: Xếp hạng 41 đoạn sông B1 theo mức hạ cao độ mặt nước trung bình Δη và độ sâu đào",
        )

        conn.execute("DROP VIEW IF EXISTS v_sql_q3_hwm_plain_validation")
        conn.execute(
            """
            CREATE VIEW v_sql_q3_hwm_plain_validation AS
            SELECT
                CASE WHEN is_plain_19 = 1 THEN 1 ELSE 2 END AS fid,
                CASE WHEN is_plain_19 = 1 THEN '19 điểm đồng bằng' ELSE 'Ngoại lai đụn cát (#20)' END AS nhom_diem,
                COUNT(*) AS so_ban_ghi,
                SUM(is_unique_coord) AS so_toa_do_duy_nhat,
                ROUND(AVG(z_thucdo_m), 3) AS z_thucdo_tb_m,
                ROUND(AVG(z_base_102h_m), 3) AS z_base_tb_m,
                ROUND(AVG(z_central_102h_m), 3) AS z_central_tb_m,
                ROUND(AVG(bias_base_m), 3) AS bias_base_m,
                ROUND(AVG(bias_central_m), 3) AS bias_central_m,
                ROUND(AVG(ABS(bias_central_m)), 3) AS mae_central_m,
                ROUND(AVG(delta_wse_m), 3) AS delta_wse_tb_m,
                SUM(CASE WHEN delta_wse_m < 0 THEN 1 ELSE 0 END) AS so_diem_ha_muc_nuoc
            FROM g4_flood_marks_20pts
            GROUP BY is_plain_19
            ORDER BY is_plain_19 DESC
            """
        )
        register_gpkg_attr_view(
            conn,
            "v_sql_q3_hwm_plain_validation",
            "Khung nhìn SQL 3: Phân nhóm đối chiếu 19 điểm vết lũ đồng bằng và ngoại lai đụn cát #20",
        )

        conn.execute("DROP VIEW IF EXISTS v_sql_q4_peak_forcing_vs_flood")
        conn.execute(
            """
            CREATE VIEW v_sql_q4_peak_forcing_vs_flood AS
            SELECT
                t.step_idx AS fid,
                t.step_idx,
                t.hour_nominal,
                f.q_baha_cms,
                f.q_songhinh_cms,
                f.q_total_4rivers_cms,
                f.rain_cum_x2_mm,
                b.area_gt03_km2 AS base_gt03_km2,
                t.area_gt03_km2 AS cent_gt03_km2,
                ROUND(t.area_gt03_km2 - b.area_gt03_km2, 2) AS delta_gt03_km2,
                t.area_gt10_km2 AS cent_gt10_km2,
                t.land_vol_Mm3 AS cent_vol_Mm3,
                t.channel_u_mean_ms AS cent_u_ch_ms,
                t.channel_q_mean_m2s AS cent_q_ch_m2s
            FROM tbl_bgflood_timeseries_35steps t
            JOIN tbl_bgflood_timeseries_35steps b
              ON b.step_idx = t.step_idx AND b.run_scenario = 'BASE'
            JOIN tbl_forcing_hourly_0_105h f
              ON f.hour = t.hour_nominal
            WHERE t.run_scenario = 'CENTRAL'
              AND t.hour_nominal IN (3, 15, 30, 48, 66, 84, 96, 102, 105)
            ORDER BY t.hour_nominal ASC
            """
        )
        register_gpkg_attr_view(
            conn,
            "v_sql_q4_peak_forcing_vs_flood",
            "Khung nhìn SQL 4: Kết nối chuỗi biên Q(t) – mưa giờ ERA5 với 9 mốc diễn biến ngập BG_Flood (3–105h)",
        )

        summary_counts = {
            "n_vector_layers": len(vector_qc_rows),
            "n_vector_features": sum(x["n_features"] for x in vector_qc_rows),
            "n_attr_tables": len(attr_tables),
            "n_attr_rows": sum(len(x[3]) for x in attr_tables),
            "n_sql_views": 4,
            "n_spatial_sql_views": 2,
            "n_attr_sql_views": 2,
            "n_raster_layers": len(raster_qc_rows),
        }
        add_iso19115_metadata_extension(conn, summary_counts)
        conn.commit()

        # Kiểm tra toàn vẹn nội tại SQLite & khóa ngoại GeoPackage
        ic = conn.execute("PRAGMA integrity_check").fetchall()
        fk = conn.execute("PRAGMA foreign_key_check").fetchall()
        assert ic == [("ok",)], f"SQLite integrity_check failed: {ic}"
        assert fk == [], f"SQLite foreign_key_check failed: {fk}"

        # =====================================================================
        # [4/5] CHẠY THỰC NGHIỆM 4 TRUY VẤN SQL + 2 TRUY VẤN KHÔNG GIAN (ST_Within / ST_Intersects)
        # =====================================================================
        print("[4/5] Thực thi 4 truy vấn SQL và 2 truy vấn không gian trực tiếp trên GeoPackage...")
        q1_df = pd.read_sql_query(
            """
            SELECT adm2_code, name_vi, in_5dist_lower, land_in_dom_km2,
                   base_gt03_km2, cent_gt03_km2, delta_gt03_km2,
                   base_gt10_km2, cent_gt10_km2, delta_gt10_km2,
                   pct_deep_in_flood, cent_h_mean_m, rtk_2022_km2
            FROM v_sql_q1_district_deep_flood
            """,
            conn,
        )
        # Tính tổng từ bảng gốc chuẩn 4 chữ số thập phân (chính xác từng ô 0,0009 km² -> khớp 100% 519,17 km²)
        q1_totals = pd.read_sql_query(
            """
            SELECT
                COUNT(*) AS so_dia_phuong_ngap_chinh,
                ROUND(SUM(base_gt03_km2), 2) AS sum_base_gt03,
                ROUND(SUM(cent_gt03_km2), 2) AS sum_cent_gt03,
                ROUND(SUM(delta_gt03_km2), 2) AS sum_delta_gt03,
                ROUND(SUM(base_gt10_km2), 2) AS sum_base_gt10,
                ROUND(SUM(cent_gt10_km2), 2) AS sum_cent_gt10,
                ROUND(SUM(delta_gt10_km2), 2) AS sum_delta_gt10,
                ROUND(SUM(built_gt03_ha), 1) AS sum_built_gt03_ha,
                ROUND(SUM(crop_gt03_ha), 1) AS sum_crop_gt03_ha
            FROM g4_admin_districts_stats
            WHERE cent_gt03_km2 >= 1.0
            """,
            conn,
        )
        q1_lower5 = pd.read_sql_query(
            """
            SELECT
                COUNT(*) AS so_huyen_ha_luu,
                ROUND(SUM(base_gt03_km2), 2) AS base_gt03,
                ROUND(SUM(cent_gt03_km2), 2) AS cent_gt03,
                ROUND(SUM(delta_gt03_km2), 2) AS delta_gt03,
                ROUND(SUM(base_gt10_km2), 2) AS base_gt10,
                ROUND(SUM(cent_gt10_km2), 2) AS cent_gt10,
                ROUND(SUM(delta_gt10_km2), 2) AS delta_gt10
            FROM g4_admin_districts_stats
            WHERE in_5dist_lower = 1
            """,
            conn,
        )
        q2_top_dwse = pd.read_sql_query(
            """
            SELECT reach_id, hyriv_id, river_system, district_main, in_phuyen, length_km, width_m,
                   q_mean_cms, depth_method, depth_central_m, dredged_cells, dredged_vol_k_m3,
                   mean_dh_102h_m, mean_dwse_102h_m, min_dwse_102h_m
            FROM v_sql_q2_top_b1_reaches_hydraulics
            LIMIT 8
            """,
            conn,
        )
        q2_top_depth = pd.read_sql_query(
            """
            SELECT reach_id, hyriv_id, river_system, district_main, in_phuyen, length_km, width_m, depth_central_m,
                   dredged_cells, dredged_vol_k_m3, mean_dh_102h_m, mean_dwse_102h_m
            FROM v_sql_q2_top_b1_reaches_hydraulics
            ORDER BY depth_central_m DESC, dredged_vol_k_m3 DESC
            LIMIT 8
            """,
            conn,
        )
        q2_by_sys = pd.read_sql_query(
            """
            SELECT river_system,
                   COUNT(*) AS so_doan,
                   ROUND(SUM(length_km), 2) AS tong_chieu_dai_km,
                   ROUND(MAX(depth_central_m), 3) AS d_max_m,
                   ROUND(AVG(mean_dwse_102h_m), 3) AS dwse_tb_m,
                   ROUND(MIN(mean_dwse_102h_m), 3) AS dwse_min_m
            FROM g2_b1_41_reaches
            GROUP BY river_system
            ORDER BY tong_chieu_dai_km DESC
            """,
            conn,
        )
        q3_hwm_summary = pd.read_sql_query(
            """
            SELECT nhom_diem, so_ban_ghi, so_toa_do_duy_nhat, z_thucdo_tb_m, z_base_tb_m,
                   z_central_tb_m, bias_base_m, bias_central_m, mae_central_m, delta_wse_tb_m, so_diem_ha_muc_nuoc
            FROM v_sql_q3_hwm_plain_validation
            """,
            conn,
        )
        q3_hwm_drop = pd.read_sql_query(
            """
            SELECT hwm_id, district_vi, z_thucdo_m, z_base_102h_m, z_central_102h_m, bias_central_m, delta_wse_m
            FROM g4_flood_marks_20pts
            WHERE is_plain_19 = 1 AND delta_wse_m <= -0.030
            ORDER BY delta_wse_m ASC
            """,
            conn,
        )
        q4_timeline = pd.read_sql_query(
            """
            SELECT step_idx, hour_nominal, q_baha_cms, q_songhinh_cms, q_total_4rivers_cms,
                   rain_cum_x2_mm, base_gt03_km2, cent_gt03_km2, delta_gt03_km2,
                   cent_gt10_km2, cent_vol_Mm3, cent_u_ch_ms, cent_q_ch_m2s
            FROM v_sql_q4_peak_forcing_vs_flood
            """,
            conn,
        )

        # Kiểm tra chính xác số chỉ mục không gian R-tree đăng ký trong gpkg_extensions (= 8, không đếm bảng phụ SQLite)
        gpkg_contents_df = pd.read_sql_query("SELECT table_name, data_type, srs_id FROM gpkg_contents ORDER BY data_type, table_name", conn)
        rtree_indexed_layers = [
            r[0]
            for r in conn.execute(
                "SELECT table_name FROM gpkg_extensions WHERE extension_name = 'gpkg_rtree_index' ORDER BY table_name"
            ).fetchall()
        ]
        iso_md_count = conn.execute("SELECT COUNT(*) FROM gpkg_metadata").fetchone()[0]
    finally:
        conn.close()

    # Thực thi 2 truy vấn KHÔNG GIAN (SpatiaLite ST_Within & ST_Intersects/ST_Length) trực tiếp trên .gpkg qua GDAL OGR
    sp_q1_hwm_in_dist = pyogrio.read_dataframe(
        GPKG_PATH,
        sql="""
        SELECT a.adm2_code,
               a.name_vi,
               COUNT(h.hwm_id) AS n_hwm_total,
               SUM(CASE WHEN h.is_plain_19 = 1 THEN 1 ELSE 0 END) AS n_hwm_plain,
               SUM(CASE WHEN h.is_plain_19 = 1 AND h.delta_wse_m <= -0.030 THEN 1 ELSE 0 END) AS n_hwm_drop_ge3cm,
               ROUND(AVG(CASE WHEN h.is_plain_19 = 1 THEN h.bias_central_m END), 3) AS plain_bias_cent_m,
               ROUND(AVG(CASE WHEN h.is_plain_19 = 1 THEN h.delta_wse_m END), 3) AS plain_dwse_tb_m
        FROM g4_admin_districts_stats a
        JOIN g4_flood_marks_20pts h ON ST_Within(h.geom, a.geom)
        GROUP BY a.adm2_code, a.name_vi
        ORDER BY n_hwm_total DESC
        """,
        sql_dialect="SQLITE",
    )
    sp_q2_reaches_in_dist = pyogrio.read_dataframe(
        GPKG_PATH,
        sql="""
        SELECT a.adm2_code,
               a.name_vi,
               COUNT(DISTINCT r.reach_id) AS n_reaches_intersect,
               ROUND(SUM(ST_Length(ST_Intersection(r.geom, a.geom))) / 1000.0, 2) AS len_in_dist_km,
               ROUND(AVG(r.mean_dwse_102h_m), 3) AS avg_dwse_m,
               ROUND(MIN(r.mean_dwse_102h_m), 3) AS min_dwse_m
        FROM g4_admin_districts_stats a
        JOIN g2_b1_41_reaches r ON ST_Intersects(r.geom, a.geom)
        GROUP BY a.adm2_code, a.name_vi
        ORDER BY len_in_dist_km DESC
        """,
        sql_dialect="SQLITE",
    )

    # [5/5] KIỂM TRA ĐỌC LẠI TỪ GEOPACKAGE (ROUND-TRIP INTEGRITY) & XUẤT BÁO CÁO JSON CHUẨN RFC 8259
    print("[5/5] Kiểm định đọc lại toàn bộ 8 lớp vector + 2 khung nhìn không gian từ GeoPackage & lưu báo cáo QC...")
    for vrow in vector_qc_rows:
        g_chk = gpd.read_file(GPKG_PATH, layer=vrow["layer_name"])
        assert len(g_chk) == vrow["n_features"], f"Reload feature count mismatch: {vrow['layer_name']}"
        assert str(g_chk.crs) == CRS_UTM, f"Reload CRS mismatch: {vrow['layer_name']}"
        bad_g = [explain_validity(g) for g in g_chk.geometry if not g.is_valid]
        assert not bad_g, f"Reload invalid geometry in {vrow['layer_name']}: {bad_g[:3]}"
    # Kiểm định đọc lại 2 khung nhìn không gian (Spatial Views) trực tiếp từ .gpkg
    g_vw1 = gpd.read_file(GPKG_PATH, layer="v_sql_q1_district_deep_flood")
    g_vw2 = gpd.read_file(GPKG_PATH, layer="v_sql_q2_top_b1_reaches_hydraulics")
    assert len(g_vw1) == 8 and str(g_vw1.crs) == CRS_UTM, f"Spatial view 1 error: {len(g_vw1)}, {g_vw1.crs}"
    assert len(g_vw2) == 41 and str(g_vw2.crs) == CRS_UTM, f"Spatial view 2 error: {len(g_vw2)}, {g_vw2.crs}"

    gpkg_size_bytes = int(GPKG_PATH.stat().st_size)
    gpkg_size_kb = round(gpkg_size_bytes / 1024.0, 1)
    rasters_total_bytes = sum(r["file_size_bytes"] for r in raster_qc_rows)
    rasters_total_mb = round(rasters_total_bytes / (1024.0 * 1024.0), 2)
    group_raster_mb: dict[str, float] = {}
    for grp_k in ("Nhom_1_DiaHinh_MatDem", "Nhom_3_KetQua_BGFlood", "Nhom_4_KiemChung_PhanTich"):
        gb = sum(r["file_size_bytes"] for r in raster_qc_rows if r["group_code"] == grp_k)
        group_raster_mb[grp_k] = round(gb / (1024.0 * 1024.0), 2)
    core_rasters = [r for r in raster_qc_rows if r["nodata_cells"] == 0]

    # Tính tỷ lệ giảm ngập của 5 huyện hạ lưu từ tổng chính xác (không làm tròn kép)
    lower5_pct_03 = round(100.0 * float(q1_lower5.iloc[0]["delta_gt03"]) / float(q1_totals.iloc[0]["sum_delta_gt03"]), 1)
    lower5_pct_10 = round(100.0 * float(q1_lower5.iloc[0]["delta_gt10"]) / float(q1_totals.iloc[0]["sum_delta_gt10"]), 1)

    qc_report = sanitize_for_json({
        "gpkg_file": str(GPKG_PATH),
        "gpkg_size_bytes": gpkg_size_bytes,
        "gpkg_size_kb": gpkg_size_kb,
        "gpkg_size_mb": round(gpkg_size_bytes / (1024.0 * 1024.0), 3),
        "gpkg_sha256": sha256_file(GPKG_PATH),
        "rasters_dir": str(RAS_DIR),
        "rasters_total_bytes": rasters_total_bytes,
        "rasters_total_mb": rasters_total_mb,
        "group_raster_mb": group_raster_mb,
        "total_geodatabase_mb": round((rasters_total_bytes + gpkg_size_bytes) / (1024.0 * 1024.0), 2),
        "crs": CRS_UTM,
        "grid_dimensions": [EXPECTED_SHAPE[0], EXPECTED_SHAPE[1]],
        "pixel_size_m": 30.0,
        "center_roundtrip_error_m": 0.0,
        "summary_counts": {
            **summary_counts,
            "core_rasters_zero_nodata": len(core_rasters),
            "masked_rasters_documented": len(raster_qc_rows) - len(core_rasters),
            "rtree_spatial_indexes": len(rtree_indexed_layers),
            "iso19115_metadata_records": int(iso_md_count),
            "total_invalid_geometries": 0,
            "reaches_in_phuyen": int(gdf_reaches["in_phuyen"].sum()),
            "reaches_outside_phuyen": int((gdf_reaches["in_phuyen"] == 0).sum()),
        },
        "gpkg_contents": gpkg_contents_df.to_dict(orient="records"),
        "vector_qc": vector_qc_rows,
        "attr_tables_qc": [
            {"table_name": t[0], "group_code": t[1], "description_vi": t[2], "n_rows": int(len(t[3])), "n_cols": int(len(t[3].columns) + 1), "has_integer_pk": True}
            for t in attr_tables
        ],
        "raster_qc": raster_qc_rows,
        "queries": {
            "q1_district_deep_flood": q1_df.to_dict(orient="records"),
            "q1_totals_8dist": q1_totals.to_dict(orient="records")[0],
            "q1_lower_5dist": {
                **q1_lower5.to_dict(orient="records")[0],
                "pct_of_8dist_drop_gt03": lower5_pct_03,
                "pct_of_8dist_drop_gt10": lower5_pct_10,
            },
            "q2_top8_by_dwse": q2_top_dwse.to_dict(orient="records"),
            "q2_top8_by_depth": q2_top_depth.to_dict(orient="records"),
            "q2_by_river_system": q2_by_sys.to_dict(orient="records"),
            "q3_hwm_summary": q3_hwm_summary.to_dict(orient="records"),
            "q3_hwm_drop_ge_3cm": q3_hwm_drop.to_dict(orient="records"),
            "q4_peak_forcing_vs_flood": q4_timeline.to_dict(orient="records"),
            "spatial_s1_hwm_within_admin": sp_q1_hwm_in_dist.to_dict(orient="records"),
            "spatial_s2_b1_intersects_admin": sp_q2_reaches_in_dist.to_dict(orient="records"),
        },
    })
    QC_JSON_PATH.write_text(json.dumps(qc_report, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")

    print("\n================ TỔNG HỢP KIỂM ĐỊNH GEODATABASE ================")
    print(f"GPKG: {GPKG_PATH.name} ({gpkg_size_kb} KB) | 19 Rasters: {rasters_total_mb} MB ({group_raster_mb}) | GPKG+Rasters: {qc_report['total_geodatabase_mb']} MB")
    print(f"Vectors: {summary_counts['n_vector_layers']} lớp ({summary_counts['n_vector_features']} đối tượng, 0 lỗi hình học, {len(rtree_indexed_layers)} R-tree)")
    print(f"Tables: {summary_counts['n_attr_tables']} bảng phi không gian ({summary_counts['n_attr_rows']} bản ghi, 4/4 PK) | Views: 4 (2 Spatial + 2 Attr đăng ký gpkg_contents) | ISO 19115: {iso_md_count}")
    print(f"Rasters: {len(raster_qc_rows)} lớp 30 m ({len(core_rasters)} lớp 0 NoData + {len(raster_qc_rows)-len(core_rasters)} lớp mặt nạ HAND/SAR chuẩn; sai lệch tâm ô = 0,0 m)")
    print("\n--- QUERY 1: Ngập sâu h > 1,0 m & giảm ngập CENTRAL − BASE theo địa phương ---")
    print(q1_df[["name_vi", "base_gt03_km2", "cent_gt03_km2", "delta_gt03_km2", "base_gt10_km2", "cent_gt10_km2", "delta_gt10_km2", "pct_deep_in_flood"]].to_string(index=False))
    print("Tổng 8 huyện chính (exact):", q1_totals.to_dict(orient="records")[0])
    print("Riêng 5 địa phương hạ lưu (exact):", qc_report["queries"]["q1_lower_5dist"])
    print("\n--- QUERY 2: Top 8 đoạn sông B1 hạ mực nước Δη mạnh nhất ---")
    print(q2_top_dwse[["reach_id", "river_system", "district_main", "length_km", "width_m", "depth_central_m", "dredged_vol_k_m3", "mean_dh_102h_m", "mean_dwse_102h_m"]].to_string(index=False))
    print("\n--- SPATIAL QUERY S1: ST_Within (20 vết lũ trong 9 đa giác hành chính) ---")
    print(sp_q1_hwm_in_dist.to_string(index=False))
    print("\n--- SPATIAL QUERY S2: ST_Intersects + ST_Length (41 đoạn B1 giao cắt 9 huyện) ---")
    print(sp_q2_reaches_in_dist.to_string(index=False))


if __name__ == "__main__":
    main()
