# -*- coding: utf-8 -*-
import os
os.environ["GDAL_PAM_ENABLED"] = "NO"
import json
import math
from pathlib import Path
import numpy as np
import rasterio
from rasterio.features import rasterize
from rasterio.warp import transform, transform_geom

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get("PHUYEN_DATA_DIR", str(REPO_ROOT / "data")))
OUT_DIR = REPO_ROOT / "outputs" / "ground_truth"

def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # 1. Inspect BG_param file
    param_txt = (REPO_ROOT / "configs/BG_param_PhuYen_30m_BASE.txt").read_text(encoding="utf-8", errors="ignore")
    print("=== BG_param ===")
    print(param_txt)

    # 2. Compute exact mesh block statistics on Phu Yen 2100x2100 DEM (blkwidth=16, mask=-4.0 or 9999)
    with rasterio.open(DATA_DIR / "gis/PhuYen_DEM_30m_V48_BASE_COPERNICUS.tif") as src:
        dem_b = src.read(1)
        aff = src.transform
        crs = src.crs
        bounds = src.bounds
        nodata = src.nodata

    print(f"DEM shape={dem_b.shape}, bounds={bounds}, nodata={nodata}, min={np.nanmin(dem_b)}, max={np.nanmax(dem_b)}")

    # Also check how Bathy asc/tif has mask values
    bathy_files = list((DATA_DIR / "gis").glob("*DEM*")) + list((DATA_DIR / "gis").glob("*DEM*"))
    print("Bathy files:", [p.name for p in bathy_files[:10]])

    # Check valid cells vs masked ocean cells in BASE_depth_t102h.tif & Bathy
    with rasterio.open(DATA_DIR / "comparison/BASE_depth_t102h.tif") as s_hb, \
         rasterio.open(DATA_DIR / "comparison/CENTRAL_depth_t102h.tif") as s_hc, \
         rasterio.open(DATA_DIR / "comparison/BASE_wse_t102h.tif") as s_zb_wse, \
         rasterio.open(DATA_DIR / "comparison/CENTRAL_wse_t102h.tif") as s_zc_wse:
        h_base = s_hb.read(1)
        h_cent = s_hc.read(1)
        zs_base = s_zb_wse.read(1)
        zs_cent = s_zc_wse.read(1)

    valid_sim_cells = np.isfinite(h_cent)
    print(f"Valid simulated cells in NetCDF/GeoTIFF: {int(np.sum(valid_sim_cells))} / {h_cent.size} ({100*np.sum(valid_sim_cells)/h_cent.size:.2f}%)")

    # Count 16x16 blocks covering 2100x2100 (132 x 132 = 17,424 candidate blocks)
    ny, nx = h_cent.shape
    bw = 16
    nbx = math.ceil(nx / bw)
    nby = math.ceil(ny / bw)
    active_blks = 0
    full_valid_blks = 0
    for by in range(nby):
        for bx in range(nbx):
            sub = valid_sim_cells[by*bw : min((by+1)*bw, ny), bx*bw : min((bx+1)*bw, nx)]
            if np.any(sub):
                active_blks += 1
            if sub.shape == (bw, bw) and np.all(sub):
                full_valid_blks += 1
    print(f"Grid {nx}x{ny}: candidate 16x16 blocks = {nbx}x{nby} = {nbx*nby}, active blocks = {active_blks}, skipped blocks = {nbx*nby - active_blks}")

    # 3. Inspect WorldCover -> Manning n mapping & IL/CL rasters
    with rasterio.open(DATA_DIR / "gis/worldcover2021_mode_30m.tif") as s_wc:
        wc_mode = s_wc.read(1)
    with rasterio.open(DATA_DIR / "gis/PhuYen_manning_30m_V43.asc") as s_mn:
        mn_arr = s_mn.read(1)

    print("=== WorldCover class distribution & Manning n in upstream vs downstream ===")
    for code in sorted(np.unique(wc_mode)):
        if code == 0:
            continue
        cnt = int(np.sum(wc_mode == code))
        vals_up = np.unique(np.round(mn_arr[(wc_mode == code) & (np.arange(nx)[None, :] < 1050)], 4))
        vals_dn = np.unique(np.round(mn_arr[(wc_mode == code) & (np.arange(nx)[None, :] >= 1050) & (np.arange(nx)[None, :] < 1785)], 4))
        print(f"  WC code {code:3d}: cells={cnt:8d} ({cnt*900/1e6:7.2f} km2) | upstream n={vals_up[:5]} | downstream n={vals_dn[:5]}")

    # Check IL/CL files if any
    il_files = list((DATA_DIR / "gis").glob("*il*")) + list((DATA_DIR / "gis").glob("*cl*")) + list((DATA_DIR / "gis").glob("*infil*")) + list((DATA_DIR / "gis").glob("*IL*")) + list((DATA_DIR / "gis").glob("*infil*"))
    print("IL/CL files:", [str(p) for p in il_files[:10]])

    # 4. Compute FULL BASE vs CENTRAL comparison for Le Duc Hanh (2022) AND Luong Huu Dung (2024)
    with rasterio.open(DATA_DIR / "gis/worldcover2021_water_fraction_30m.tif") as s_wf:
        wf = s_wf.read(1)

    zb_base = zs_base - h_base
    valid_land = np.isfinite(h_cent) & np.isfinite(wf) & (wf >= 0.0) & (wf <= 0.5)

    gj = json.loads((DATA_DIR / "admin/gadm41_VNM_2.json").read_text(encoding="utf-8"))
    name_fix = {
        "TuyHoà": "TP. Tuy Hòa",
        "ĐôngHòa": "TX. Đông Hòa",
        "PhúHoà": "Huyện Phú Hòa",
        "TâyHoà": "Huyện Tây Hòa",
    }
    py_shapes = []
    dist_id_to_name = {}
    nid = 1
    for feat in gj["features"]:
        p = feat["properties"]
        if "PhúYên" in p.get("NAME_1", "").replace(" ", ""):
            rn2 = p.get("NAME_2", "").replace(" ", "")
            geom_utm = transform_geom("EPSG:4326", str(crs), feat["geometry"])
            py_shapes.append((geom_utm, nid))
            dist_id_to_name[nid] = name_fix.get(rn2, rn2)
            nid += 1

    dist_raster = rasterize(py_shapes, out_shape=h_cent.shape, transform=aff, fill=0, dtype=np.int32)
    CELL_KM2 = 0.0009

    ldh_2022 = {
        "Huyện Tây Hòa": 127.04,
        "TX. Đông Hòa": 89.38,
        "Huyện Phú Hòa": 66.72,
        "TP. Tuy Hòa": 27.08,
    }
    print("\n=== LE DUC HANH (2022) vs BASE & CENTRAL ===")
    comp_4dist = []
    for dname, obs_km2 in ldh_2022.items():
        did = next(k for k, v in dist_id_to_name.items() if v == dname)
        m_all = (dist_raster == did) & valid_land
        m_low = m_all & (zb_base < 25.0)
        b_all_03 = float(np.sum(m_all & (h_base > 0.3)) * CELL_KM2)
        c_all_03 = float(np.sum(m_all & (h_cent > 0.3)) * CELL_KM2)
        b_low_01 = float(np.sum(m_low & (h_base > 0.1)) * CELL_KM2)
        c_low_01 = float(np.sum(m_low & (h_cent > 0.1)) * CELL_KM2)
        b_low_03 = float(np.sum(m_low & (h_base > 0.3)) * CELL_KM2)
        c_low_03 = float(np.sum(m_low & (h_cent > 0.3)) * CELL_KM2)
        comp_4dist.append({
            "district": dname,
            "ldh_km2": obs_km2,
            "base_all_03_km2": round(b_all_03, 2),
            "cent_all_03_km2": round(c_all_03, 2),
            "diff_all_03_km2": round(c_all_03 - b_all_03, 2),
            "base_low_01_km2": round(b_low_01, 2),
            "cent_low_01_km2": round(c_low_01, 2),
            "base_low_03_km2": round(b_low_03, 2),
            "cent_low_03_km2": round(c_low_03, 2),
        })
        print(f"  {dname:15s}: LDH={obs_km2:6.2f} | BASE(h>0.3)={b_all_03:6.2f}, CENT(h>0.3)={c_all_03:6.2f} (diff={c_all_03-b_all_03:+.2f}) | Low<25m h>0.1: BASE={b_low_01:6.2f}, CENT={c_low_01:6.2f}")

    print("  SUM 4 DIST:",
          "LDH=", round(sum(x["ldh_km2"] for x in comp_4dist), 2),
          "BASE_03=", round(sum(x["base_all_03_km2"] for x in comp_4dist), 2),
          "CENT_03=", round(sum(x["cent_all_03_km2"] for x in comp_4dist), 2),
          "BASE_low01=", round(sum(x["base_low_01_km2"] for x in comp_4dist), 2),
          "CENT_low01=", round(sum(x["cent_low_01_km2"] for x in comp_4dist), 2))

    # 5. Luong Huu Dung (2024) 20 flood marks: BASE vs CENTRAL
    lhd_marks = [
        (1, 109.18, 12.94, 14.11, 14.49),
        (2, 109.19, 12.94, 13.18, 12.92),
        (3, 109.21, 12.94, 11.47, 11.26),
        (4, 109.21, 12.95, 11.95, 11.76),
        (5, 109.25, 12.96, 8.95, 8.65),
        (6, 109.23, 12.96, 9.81, 10.08),
        (7, 109.25, 12.96, 9.15, 9.03),
        (8, 109.23, 12.96, 10.32, 10.64),
        (9, 109.39, 12.96, 4.70, 4.45),
        (10, 109.19, 12.96, 13.59, 13.39),
        (11, 109.38, 12.97, 5.26, 4.97),
        (12, 109.24, 12.97, 11.06, 10.91),
        (13, 109.37, 12.97, 5.02, 4.82),
        (14, 109.38, 12.97, 5.77, 5.94),
        (15, 109.25, 12.97, 9.13, 9.28),
        (16, 109.34, 12.97, 4.08, 3.97),
        (17, 109.17, 12.98, 17.06, 17.44),
        (18, 109.21, 12.98, 13.06, 12.71),
        (19, 109.13, 12.98, 17.60, 17.79),
        (20, 109.38, 12.98, 5.62, 5.44),
    ]
    xs_u, ys_u = transform("EPSG:4326", str(crs), [pt[1] for pt in lhd_marks], [pt[2] for pt in lhd_marks])
    inv_aff = ~aff
    marks_bc = []
    for (mid, lon, lat, z_obs, z_hec), ux, uy in zip(lhd_marks, xs_u, ys_u):
        col_f, row_f = inv_aff * (ux, uy)
        r, c = int(round(row_f)), int(round(col_f))
        r0, r1 = max(0, r - 15), min(ny, r + 16)
        c0, c1 = max(0, c - 15), min(nx, c + 16)
        wb_m = np.isfinite(zs_base[r0:r1, c0:c1]) & (h_base[r0:r1, c0:c1] > 0.1)
        wc_m = np.isfinite(zs_cent[r0:r1, c0:c1]) & (h_cent[r0:r1, c0:c1] > 0.1)
        zb_m = float(np.nanmedian(zs_base[r0:r1, c0:c1][wb_m]))
        zc_m = float(np.nanmedian(zs_cent[r0:r1, c0:c1][wc_m]))
        marks_bc.append({
            "id": mid, "lon": lon, "lat": lat, "z_obs": z_obs, "z_hec": z_hec,
            "zs_base": round(zb_m, 3), "zs_cent": round(zc_m, 3), "diff_c_minus_b": round(zc_m - zb_m, 3)
        })

    obs_arr = np.array([m["z_obs"] for m in marks_bc])
    b_arr = np.array([m["zs_base"] for m in marks_bc])
    c_arr = np.array([m["zs_cent"] for m in marks_bc])
    print("\n=== LUONG HUU DUNG (2024) 20 MARKS: BASE vs CENTRAL ===")
    print(f"  20 points: R_base={np.corrcoef(obs_arr, b_arr)[0,1]:.4f}, R_cent={np.corrcoef(obs_arr, c_arr)[0,1]:.4f}")
    print(f"  20 points: RMSE_base={np.sqrt(np.mean((b_arr-obs_arr)**2)):.3f} m, RMSE_cent={np.sqrt(np.mean((c_arr-obs_arr)**2)):.3f} m")
    print(f"  20 points: MAE_base={np.mean(np.abs(b_arr-obs_arr)):.3f} m, MAE_cent={np.mean(np.abs(c_arr-obs_arr)):.3f} m")
    print(f"  19 points (excl #20 coastal dune rounding): R_base={np.corrcoef(obs_arr[:19], b_arr[:19])[0,1]:.4f}, R_cent={np.corrcoef(obs_arr[:19], c_arr[:19])[0,1]:.4f}, RMSE_base={np.sqrt(np.mean((b_arr[:19]-obs_arr[:19])**2)):.3f} m, RMSE_cent={np.sqrt(np.mean((c_arr[:19]-obs_arr[:19])**2)):.3f} m")
    for m in marks_bc:
        print(" ", m)

    (OUT_DIR / "ground_truth_metrics.json").write_text(json.dumps({
        "grid_blocks": {"nx": nx, "ny": ny, "nbx": nbx, "nby": nby, "total_candidate_blocks": nbx * nby, "active_blocks": active_blks, "skipped_blocks": nbx * nby - active_blks, "valid_cells": int(np.sum(valid_sim_cells))},
        "comp_4dist": comp_4dist,
        "marks_bc": marks_bc,
    }, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
