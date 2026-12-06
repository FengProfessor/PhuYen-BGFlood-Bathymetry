# -*- coding: utf-8 -*-
"""
Kiểm chứng độc lập toàn bộ dữ liệu thực tế cho 4 hộp đặt nguồn xả lũ (river),
diện tích ngập NetCDF lúc 15h trong/ngoài 5 huyện, công trình thủy điện/đập dâng trên OSM/DEM,
và trạng thái HTTP 200 + nội dung đối chứng của các nguồn mở mới.
"""
from __future__ import annotations

import json
from pathlib import Path
import ssl
import sys
import urllib.request

import geopandas as gpd
from netCDF4 import Dataset
import numpy as np
from pyproj import Transformer
import rasterio
from rasterio.features import rasterize
from shapely.geometry import Point

sys.stdout.reconfigure(encoding="utf-8")

import os
REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get("PHUYEN_DATA_DIR", str(REPO_ROOT / "data")))
ROOT = REPO_ROOT / "outputs" / "forcing_audit"
GIS_DIR = DATA_DIR / "gis"
FIN_DIR = DATA_DIR
NC_CENT = DATA_DIR / "netcdf" / "V49_Method1_ScopeB1_CENTRAL.nc"
POLY_DATA = DATA_DIR / "admin"
OSM_DIR = DATA_DIR / "osm"

RIVERS = [
    ("1_BaHa", "xa_lu_BaHa_Nov2021_V40_sync.txt", 270030.0, 270630.0, 1441000.0, 1443000.0),
    ("2_SongHinh_BanThach", "xa_lu_BanThach_V43.txt", 276000.0, 277000.0, 1424500.0, 1425500.0),
    ("3_KyLo", "xa_lu_KyLo_V40_sync.txt", 289000.0, 290000.0, 1476500.0, 1477500.0),
    ("4_TuyAn", "xa_lu_TuyAn_V40_sync.txt", 301000.0, 302000.0, 1473500.0, 1474500.0),
]


def parse_two_col(p: Path):
    ts, qs = [], []
    for ln in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split()
        if len(parts) >= 2:
            ts.append(float(parts[0]))
            qs.append(float(parts[1]))
    return np.array(ts), np.array(qs)


def main():
    out = {"rivers": [], "netcdf_15h": {}, "osm_features": [], "urls": []}

    with rasterio.open(GIS_DIR / "PhuYen_DEM_30m_V48_BASE_COPERNICUS.tif") as s_dem:
        dem = s_dem.read(1)
        tr = s_dem.transform
        b_dem = s_dem.bounds
    with rasterio.open(GIS_DIR / "worldcover2021_water_fraction_30m.tif") as s_wf:
        wf = s_wf.read(1)

    # Cell centers on 2100x2100 grid (bottom-up for BG_Floodxo/yo vs top-down for GeoTIFF)
    # Note: GeoTIFF row 0 is top (N = 1478000 - 15), row 2099 is bottom (N = 1415000 + 15)
    cols_x = b_dem.left + (np.arange(2100) + 0.5) * 30.0
    rows_y = b_dem.top - (np.arange(2100) + 0.5) * 30.0

    adm2 = gpd.read_file(POLY_DATA / "phuyen_adm2_utm.shp")
    study5 = gpd.read_file(POLY_DATA / "study_poly_5dist_utm.shp")
    u5_geom = study5.geometry.iloc[0]
    tf_wgs = Transformer.from_crs("EPSG:32649", "EPSG:4326", always_xy=True)

    f_dir = REPO_ROOT / "configs/hydrographs"
    for key, fname, xs, xe, ys, ye in RIVERS:
        # Exact updateforcing.py add_river_vec cell condition:
        # cx + delta/2 >= x_min and cx - delta/2 <= x_max (with delta=30 -> cx >= x_min - 15 and cx <= x_max + 15)
        mx = (cols_x + 15.0 >= xs) & (cols_x - 15.0 <= xe)
        my = (rows_y + 15.0 >= ys) & (rows_y - 15.0 <= ye)
        sub_dem = dem[np.ix_(my, mx)]
        sub_wf = wf[np.ix_(my, mx)]
        n_cells = int(mx.sum() * my.sum())
        area_km2 = n_cells * 900.0 / 1e6

        cx_m = 0.5 * (xs + xe)
        cy_m = 0.5 * (ys + ye)
        lon, lat = tf_wgs.transform(cx_m, cy_m)

        # Find district
        pt = Point(cx_m, cy_m)
        dists = adm2[adm2.contains(pt)]["LBL_VI"].tolist()
        in_poly5 = bool(u5_geom.contains(pt))

        t_arr, q_arr = parse_two_col(f_dir / fname)
        # Integrate 0..105h at fine dt=60s
        t_sec = np.arange(0.0, 105.0 * 3600.0 + 1.0, 60.0)
        q_sec = np.interp(t_sec, t_arr, q_arr)
        vol_Mm3 = float(np.trapezoid(q_sec, t_sec) / 1e6) if hasattr(np, "trapezoid") else float(np.trapz(q_sec, t_sec) / 1e6)

        q_15h = float(np.interp(15.0 * 3600.0, t_arr, q_arr))
        q_102h = float(np.interp(102.0 * 3600.0, t_arr, q_arr))
        q_105h = float(np.interp(105.0 * 3600.0, t_arr, q_arr))
        q_max_105 = float(q_sec.max())
        t_max_105_h = float(t_sec[int(np.argmax(q_sec))] / 3600.0)

        out["rivers"].append({
            "key": key,
            "file": fname,
            "utm_box": [xs, xe, ys, ye],
            "center_utm": [cx_m, cy_m],
            "center_wgs84": [round(lon, 5), round(lat, 5)],
            "district": dists,
            "in_5dist_poly": in_poly5,
            "nx_gpu": int(mx.sum()),
            "ny_gpu": int(my.sum()),
            "n_cells_gpu": n_cells,
            "area_km2_gpu": round(area_km2, 4),
            "zb_min": round(float(sub_dem.min()), 2),
            "zb_median": round(float(np.median(sub_dem)), 2),
            "zb_max": round(float(sub_dem.max()), 2),
            "pct_wf_gt_05": round(float((sub_wf > 0.5).mean() * 100.0), 2),
            "pct_flat_lake_208": round(float(np.isclose(sub_dem, 208.0, atol=0.1).mean() * 100.0), 2),
            "pct_flat_lake_102": round(float((sub_dem <= 105.0).mean() * 100.0), 2),
            "q_0h": float(q_arr[0]),
            "q_15h": round(q_15h, 2),
            "q_102h": round(q_102h, 2),
            "q_105h": round(q_105h, 2),
            "q_max_0_105h": round(q_max_105, 2),
            "t_max_0_105h": round(t_max_105_h, 2),
            "vol_0_105h_Mm3": round(vol_Mm3, 2),
        })

    # Check NetCDF at 15h (index 4) across districts and inside/outside 5-district polygon
    mask_5_2100 = rasterize([(u5_geom, 1)], out_shape=(2100, 2100), transform=tr, fill=0, dtype="uint8") == 1
    with Dataset(NC_CENT) as dsc:
        h_15 = np.squeeze(np.array(dsc.variables["h"][4, ::-1, :], dtype=np.float32))
    land = wf <= 0.5
    f15 = land & np.isfinite(h_15) & (h_15 > 0.3)
    out["netcdf_15h"] = {
        "total_land_gt03_km2": round(float(f15.sum() * 900.0 / 1e6), 2),
        "inside_5dist_km2": round(float((f15 & mask_5_2100).sum() * 900.0 / 1e6), 2),
        "outside_5dist_km2": round(float((f15 & (~mask_5_2100)).sum() * 900.0 / 1e6), 2),
        "by_district_km2": {},
    }
    for _, row in adm2.iterrows():
        dm = rasterize([(row.geometry, 1)], out_shape=(2100, 2100), transform=tr, fill=0, dtype="uint8") == 1
        out["netcdf_15h"]["by_district_km2"][row["LBL_VI"]] = round(float((f15 & dm).sum() * 900.0 / 1e6), 2)

    # Check OSM water polygons & waterways inside/near 63x63 km frame (reservoirs, dams, rivers)
    water_shp = OSM_DIR / "gis_osm_water_a_free_1.shp"
    if water_shp.exists():
        wa = gpd.read_file(water_shp, bbox=(108.80, 12.75, 109.45, 13.45)).to_crs("EPSG:32649")
        wa["area_km2"] = wa.geometry.area / 1e6
        big_wa = wa[wa["area_km2"] > 0.5].sort_values("area_km2", ascending=False)
        for _, r in big_wa.head(15).iterrows():
            c = r.geometry.representative_point()
            out["osm_features"].append({
                "type": "water_poly",
                "fclass": r.get("fclass"),
                "name": r.get("name"),
                "area_km2": round(float(r["area_km2"]), 2),
                "rep_utm": [round(c.x, 1), round(c.y, 1)],
            })

    # Check URLs HTTP 200
    urls_to_check = [
        "https://github.com/CyprienBosserelle/BG_Flood/wiki/Manual",
        "https://datafiles.chinhphu.vn/cpp/files/vbpq/2018/07/878-qd-ttg.signed.pdf",
        "https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=194250",
        "https://chinhsach.dmptc.gov.vn/Uploads/Thu%20vien%20tai%20lieu/Tai%20lieu%20truyen%20thong/Thien%20tai%20Viet%20Nam%202021%20fix%203.pdf",
        "https://js.vnu.edu.vn/EES/article/view/4695",
        "https://js.vnu.edu.vn/EES/article/download/4695/4078",
    ]
    ctx = ssl.create_default_context()
    for u in urls_to_check:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20, context=ctx) as resp:
                status = resp.status
                ctype = resp.headers.get("Content-Type", "")
                clen = resp.headers.get("Content-Length", "")
                sample = resp.read(4096)
            out["urls"].append({"url": u, "status": status, "content_type": ctype, "content_length": clen, "bytes_sampled": len(sample)})
        except Exception as e:
            out["urls"].append({"url": u, "error": str(e)})

    ROOT.mkdir(parents=True, exist_ok=True)
    out_path = ROOT / "audit_forcing_and_sources.json"
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
