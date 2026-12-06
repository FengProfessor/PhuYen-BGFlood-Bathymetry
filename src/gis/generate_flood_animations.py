# -*- coding: utf-8 -*-
"""Sinh video (.mp4), ảnh động (.gif) cho PowerPoint và trình chiếu tương tác (.html) quá trình lan truyền lũ 3h -> 105h từ NetCDF thực."""
from __future__ import annotations

import base64
import io
import json
import os
import shutil
import subprocess
from pathlib import Path

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, LogNorm
from matplotlib.patches import FancyBboxPatch, Patch, Polygon, Rectangle
from matplotlib.ticker import FuncFormatter
import numpy as np
import netCDF4 as nc
import rasterio
from rasterio.features import geometry_mask
from rasterio.transform import from_bounds
from PIL import Image

plt.rcParams["font.family"] = "Segoe UI"
plt.rcParams["axes.unicode_minus"] = False

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get("PHUYEN_DATA_DIR", str(REPO_ROOT / "data")))
OUT_DIR = REPO_ROOT / "outputs" / "animations"
FRAMES_FULL = OUT_DIR / "frames_full"
FRAMES_VEL = OUT_DIR / "frames_vel"

TIF_DEPTH = DATA_DIR / "comparison/CENTRAL_depth_t102h.tif"
TIF_WATER = DATA_DIR / "gis/worldcover2021_water_fraction_30m.tif"
SEA_SHP = DATA_DIR / "admin/bien_dong_utm.shp"
NC_BASE = DATA_DIR / "netcdf/V48_FORMAL_BASE_R1.nc"
NC_CENT = DATA_DIR / "netcdf/V49_Method1_ScopeB1_CENTRAL.nc"
RAIN_FILE = REPO_ROOT / "configs/rainfall/rain_v34_era5_x2.txt"
FFMPEG = os.environ.get("FFMPEG_PATH") or shutil.which("ffmpeg") or "ffmpeg"


def fmt_vn(val: float, decimals: int = 2) -> str:
    if abs(val) < 1e-12:
        val = 0.0
    neg = val < 0
    s = f"{abs(val):,.{decimals}f}"
    int_p, *dec_p = s.split(".")
    int_p = int_p.replace(",", ".")
    out = f"{int_p},{dec_p[0]}" if dec_p else int_p
    return f"−{out}" if neg else out


def parse_two_col_file(path: Path) -> tuple[np.ndarray, np.ndarray]:
    ts, vs = [], []
    for raw in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        ln = raw.strip()
        if ln and not ln.startswith("#"):
            p = ln.split()
            if len(p) >= 2:
                ts.append(float(p[0]))
                vs.append(float(p[1]))
    return np.array(ts) / 3600.0, np.array(vs)


def compute_hillshade(zb: np.ndarray, valid: np.ndarray, dx: float = 30.0) -> np.ndarray:
    z = np.where(valid, zb, 0.0)
    gy, gx = np.gradient(z, dx, dx)
    slope = np.pi / 2.0 - np.arctan(np.hypot(gx, gy) * 1.8)
    aspect = np.arctan2(-gx, gy)
    hs = np.sin(np.deg2rad(45.0)) * np.sin(slope) + np.cos(np.deg2rad(45.0)) * np.cos(slope) * np.cos(np.deg2rad(315.0) - aspect)
    shade = 0.78 + 0.20 * np.clip((hs + 1.0) / 2.0, 0.0, 1.0)
    shade[~valid] = 1.0
    return shade


def draw_north_arrow(ax, x_frac: float = 0.92, y_frac: float = 0.90, size: float = 0.085) -> None:
    """Vẽ mũi tên chỉ hướng Bắc (N) góc trên-phải trong hộp nền trắng mờ."""
    w_box, h_box = 0.072, size + 0.055
    box = FancyBboxPatch(
        (x_frac - w_box / 2.0, y_frac - size * 0.56),
        w_box, h_box,
        boxstyle="round,pad=0.008", transform=ax.transAxes,
        facecolor="white", edgecolor="#94a3b8", linewidth=0.6, alpha=0.88, zorder=10,
    )
    ax.add_patch(box)
    ax.text(x_frac, y_frac + size * 0.50, "N", transform=ax.transAxes,
            ha="center", va="bottom", fontsize=8.8, fontweight="bold", color="#0f172a", zorder=11)
    tip_y = y_frac + size * 0.42
    bot_y = y_frac - size * 0.44
    mid_y = y_frac - size * 0.16
    half_w = 0.020
    poly_l = Polygon(
        [(x_frac, tip_y), (x_frac - half_w, bot_y), (x_frac, mid_y)],
        closed=True, transform=ax.transAxes,
        facecolor="#0f172a", edgecolor="#0f172a", linewidth=0.6, zorder=11,
    )
    poly_r = Polygon(
        [(x_frac, tip_y), (x_frac, mid_y), (x_frac + half_w, bot_y)],
        closed=True, transform=ax.transAxes,
        facecolor="white", edgecolor="#0f172a", linewidth=0.7, zorder=11,
    )
    ax.add_patch(poly_l)
    ax.add_patch(poly_r)


def draw_scale_bar(ax, length_km: float = 10.0, x_frac: float = 0.95, y_frac: float = 0.05) -> None:
    """Vẽ thước tỷ lệ 2 đoạn theo tọa độ km (UTM 49N) tại góc dưới-phải."""
    xlim = ax.get_xlim()
    ylim = ax.get_ylim()
    dx_data = xlim[1] - xlim[0]
    dy_data = ylim[1] - ylim[0]
    w_frac = length_km / max(dx_data, 1e-6)
    x1 = x_frac
    x0 = x1 - w_frac
    bar_h = 0.015
    box = FancyBboxPatch(
        (x0 - 0.022, y_frac - 0.014),
        w_frac + 0.056, bar_h + 0.050,
        boxstyle="round,pad=0.006", transform=ax.transAxes,
        facecolor="white", edgecolor="#94a3b8", linewidth=0.6, alpha=0.88, zorder=10,
    )
    ax.add_patch(box)
    half = w_frac / 2.0
    ax.add_patch(Rectangle((x0, y_frac), half, bar_h, transform=ax.transAxes, facecolor="#0f172a", edgecolor="#0f172a", lw=0.7, zorder=11))
    ax.add_patch(Rectangle((x0 + half, y_frac), half, bar_h, transform=ax.transAxes, facecolor="white", edgecolor="#0f172a", lw=0.7, zorder=11))
    lbl_y = y_frac + bar_h + 0.008
    ax.text(x0, lbl_y, "0", transform=ax.transAxes, ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#0f172a", zorder=11)
    ax.text(x0 + half, lbl_y, f"{int(length_km // 2) if length_km % 2 == 0 else length_km / 2:g}", transform=ax.transAxes, ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#0f172a", zorder=11)
    ax.text(x1, lbl_y, f"{length_km:g} km", transform=ax.transAxes, ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#0f172a", zorder=11)
    _ = dy_data


def phase_label(t_h: float) -> str:
    if t_h <= 15.0:
        return "Giai đoạn 1 (3–15h): Khởi phát dòng chảy & xung lũ Hồ Sông Hinh"
    if t_h <= 57.0:
        return "Giai đoạn 2 (15–57h): Mưa lớn ERA5 & mở rộng vùng ngập nhanh"
    if t_h <= 96.0:
        return "Giai đoạn 3 (57–96h): Tích nước cận đỉnh trên đồng bằng Tuy Hòa"
    return "Giai đoạn 4 (96–105h): Xung xả mạnh Sông Ba Hạ & ngập sâu hạ lưu"


def encode_gif_and_mp4(frame_paths: list[Path], gif_out: Path, mp4_out: Path) -> None:
    # Start GIF at Frame 34 (102h) for 0.7s so static PPTX preview/printout shows the full flood dashboard,
    # then animate smoothly from Frame 1 (3h) -> Frame 35 (105h) on Slide Show loop!
    gif_order = [33] + list(range(len(frame_paths)))
    pil_frames = []
    durations = []
    for pos, idx in enumerate(gif_order):
        fp = frame_paths[idx]
        im = Image.open(fp).convert("RGB")
        w_target = 1280
        h_target = int(round(im.height * (w_target / im.width)))
        if h_target % 2 == 1:
            h_target += 1
        im_r = im.resize((w_target, h_target), Image.Resampling.LANCZOS)
        pil_frames.append(im_r.quantize(colors=256, method=Image.Quantize.MEDIANCUT))
        if pos == 0:
            durations.append(700)
        elif idx in (33, 34):
            durations.append(1300)
        elif idx in (4, 15, 27):
            durations.append(420)
        else:
            durations.append(250)

    pil_frames[0].save(
        gif_out,
        save_all=True,
        append_images=pil_frames[1:],
        duration=durations,
        loop=0,
        optimize=True,
    )

    # Build MP4 via ffmpeg concat file so pauses at 102h & 105h match nicely
    concat_txt = gif_out.with_suffix(".concat.txt")
    lines = []
    for idx, fp in enumerate(frame_paths):
        dur = 1.25 if idx in (33, 34) else (0.45 if idx in (4, 15, 27) else 0.28)
        lines.append(f"file '{fp.as_posix()}'")
        lines.append(f"duration {dur:.2f}")
    lines.append(f"file '{frame_paths[-1].as_posix()}'")
    concat_txt.write_text("\n".join(lines), encoding="utf-8")

    subprocess.run(
        [
            FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-vf", "scale=1440:-2", "-c:v", "libx264", "-crf", "19",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4_out),
        ],
        check=True, capture_output=True,
    )
    concat_txt.unlink(missing_ok=True)


def main():
    FRAMES_FULL.mkdir(parents=True, exist_ok=True)
    FRAMES_VEL.mkdir(parents=True, exist_ok=True)
    h_bh, q_bh = parse_two_col_file(REPO_ROOT / "configs/hydrographs/xa_lu_BaHa_Nov2021_V40_sync.txt")
    h_bt, q_bt = parse_two_col_file(REPO_ROOT / "configs/hydrographs/xa_lu_BanThach_V43.txt")
    h_kl, q_kl = parse_two_col_file(REPO_ROOT / "configs/hydrographs/xa_lu_KyLo_V40_sync.txt")
    h_ta, q_ta = parse_two_col_file(REPO_ROOT / "configs/hydrographs/xa_lu_TuyAn_V40_sync.txt")
    h_rn, r_ms = parse_two_col_file(RAIN_FILE)
    r_mmh = r_ms * 3600.0 * 1000.0
    mask_rn = h_rn <= 108.0

    with rasterio.open(TIF_DEPTH) as sd, rasterio.open(TIF_WATER) as sw:
        d_tif = sd.read(1, masked=True)
        w_frac = sw.read(1, masked=True)
        valid = ~(np.ma.getmaskarray(d_tif) | np.ma.getmaskarray(w_frac))
        land = valid & (w_frac.data <= 0.5)
        perm_water = valid & (w_frac.data > 0.5)
        bounds = sd.bounds
        extent = [bounds.left / 1000.0, bounds.right / 1000.0, bounds.bottom / 1000.0, bounds.top / 1000.0]

    cell_km2 = 0.0009
    cell_m2 = 900.0
    depth_colors = np.array([
        [198, 232, 247],
        [141, 203, 231],
        [74, 167, 209],
        [36, 124, 184],
        [18, 82, 142],
        [9, 46, 92],
    ], dtype=np.float32) / 255.0
    perm_rgb = np.array([196, 211, 220], dtype=np.float32) / 255.0
    edges = np.array([0.5, 1.0, 2.0, 3.0, 5.0])
    intervals = ["0,3–0,5 m", "0,5–1 m", "1–2 m", "2–3 m", "3–5 m", "> 5 m"]

    # Subdomain for velocity animation: Lower Song Ba - Dong Cam - Tuy Hoa
    c0 = int((300000.0 - bounds.left) / 30.0)
    c1 = int((332400.0 - bounds.left) / 30.0)
    r0 = int((bounds.top - 1450000.0) / 30.0)
    r1 = int((bounds.top - 1426000.0) / 30.0)
    sub_ext = [300.0, 332.4, 1426.0, 1450.0]
    xx_full = np.linspace(sub_ext[0] + 0.015, sub_ext[1] - 0.015, c1 - c0)
    yy_full = np.linspace(sub_ext[3] - 0.015, sub_ext[2] + 0.015, r1 - r0)
    sea_gdf = gpd.read_file(SEA_SHP)
    sub_transform = from_bounds(300000.0, 1426000.0, 332400.0, 1450000.0, c1 - c0, r1 - r0)
    sea_poly_mask = ~geometry_mask(
        sea_gdf.geometry,
        out_shape=(r1 - r0, c1 - c0),
        transform=sub_transform,
        invert=False,
    )

    full_frames_paths = []
    vel_frames_paths = []
    frame_meta = []

    with nc.Dataset(NC_CENT) as dsc, nc.Dataset(NC_BASE) as dsb:
        times_h = np.array(dsc.variables["time"][:], dtype=np.float64) / 3600.0
        zb_b = np.array(dsb.variables["zb"][0, ::-1, :], dtype=np.float64)
        zb_c = np.array(dsc.variables["zb"][0, ::-1, :], dtype=np.float64)
        carved = valid & ((zb_b - zb_c) > 0.01)
        shade = compute_hillshade(zb_c, valid, dx=30.0)
        base_bg = np.stack([shade, shade, shade], axis=-1)
        base_bg[perm_water] = perm_rgb
        base_bg[~valid] = 1.0

        sub_valid = valid[r0:r1, c0:c1]
        sub_carved = carved[r0:r1, c0:c1]
        sub_shade = shade[r0:r1, c0:c1]
        sea_mask = sub_valid & (~sub_carved) & sea_poly_mask
        sub_s_norm = np.clip((sub_shade - 0.78) / 0.20, 0.0, 1.0)
        sub_l = 0.74 + 0.15 * sub_s_norm
        sub_bg = np.stack([sub_l * 0.96, sub_l * 0.97, sub_l * 0.99], axis=-1).astype(np.float32)
        sub_bg[sea_mask] = np.array([203, 227, 242], dtype=np.float32) / 255.0
        sub_bg[~sub_valid] = 1.0

        vel_cmap = LinearSegmentedColormap.from_list(
            "vel_hydraulic",
            [
                (0.00, "#3B82F6"),
                (0.10, "#0EA5E9"),
                (0.24, "#14B8A6"),
                (0.44, "#F59E0B"),
                (0.66, "#EA580C"),
                (0.84, "#DC2626"),
                (1.00, "#7F1D1D"),
            ],
        )

        # Precompute time series for right-side synchronized charts
        ts_area03, ts_area10, ts_vol, ts_vchan, ts_qchan = [], [], [], [], []
        for idx in range(len(times_h)):
            hc = np.array(dsc.variables["h"][idx, ::-1, :], dtype=np.float32)
            uc = np.array(dsc.variables["u"][idx, ::-1, :], dtype=np.float32)
            vc = np.array(dsc.variables["v"][idx, ::-1, :], dtype=np.float32)
            sc = np.hypot(uc, vc)
            ts_area03.append(float((land & (hc > 0.3)).sum() * cell_km2))
            ts_area10.append(float((land & (hc > 1.0)).sum() * cell_km2))
            ts_vol.append(float(hc[land].sum() * cell_m2 / 1e6))
            ts_vchan.append(float(sc[carved].mean()))
            ts_qchan.append(float((hc[carved] * sc[carved]).mean()))

        ts_area03 = np.array(ts_area03)
        ts_area10 = np.array(ts_area10)
        ts_vol = np.array(ts_vol)

        # Render all 35 frames
        for idx in range(len(times_h)):
            t_cur = float(times_h[idx])
            hc = np.array(dsc.variables["h"][idx, ::-1, :], dtype=np.float32)
            uc = np.array(dsc.variables["u"][idx, ::-1, :], dtype=np.float32)
            vc = np.array(dsc.variables["v"][idx, ::-1, :], dtype=np.float32)
            sc = np.hypot(uc, vc)
            qc = hc * sc

            # ---- A. Full-domain Flood Wave Propagation Dashboard ----
            fig = plt.figure(figsize=(12.8, 7.2))
            gs = fig.add_gridspec(2, 2, width_ratios=[1.18, 1.0], height_ratios=[1.0, 1.0],
                                  left=0.06, right=0.96, top=0.86, bottom=0.11, wspace=0.18, hspace=0.28)
            ax_map = fig.add_subplot(gs[:, 0])
            ax_hyd = fig.add_subplot(gs[0, 1])
            ax_gro = fig.add_subplot(gs[1, 1])

            rgb = base_bg.copy()
            wet = land & (hc > 0.3)
            if wet.any():
                bins = np.digitize(hc[wet], edges, right=True)
                rgb[wet] = depth_colors[bins]
            ax_map.imshow(rgb, origin="upper", extent=extent, interpolation="nearest")
            ax_map.plot(306.52, 1439.59, marker="^", markersize=7, color="#b91c1c", markeredgecolor="white", markeredgewidth=0.8)
            ax_map.text(307.2, 1440.4, "Đồng Cam", fontsize=8.2, fontweight="bold", color="#0f2a5f",
                        bbox={"facecolor": "white", "edgecolor": "#cbd5e1", "alpha": 0.85, "pad": 1.2})
            ax_map.set_xlabel("Tọa độ Đông UTM 49N (km)", fontsize=9.5)
            ax_map.set_ylabel("Tọa độ Bắc UTM 49N (km)", fontsize=9.5)
            ax_map.set_title(f"Bản đồ độ sâu ngập tại t = {t_cur:.0f} giờ (Khung {idx+1}/35)", fontsize=11.0, fontweight="bold", color="#0f2a5f", pad=6)
            ax_map.grid(color="#555555", alpha=0.18, linewidth=0.45)
            draw_north_arrow(ax_map, x_frac=0.92, y_frac=0.91, size=0.078)
            draw_scale_bar(ax_map, length_km=10.0, x_frac=0.955, y_frac=0.04)

            handles = [
                Patch(facecolor="#e5e5e5", edgecolor="#999999", lw=0.4, label="Đất h ≤ 0,3 m"),
                Patch(facecolor=perm_rgb, edgecolor="#999999", lw=0.4, label="Mặt nước cố định"),
            ] + [Patch(facecolor=depth_colors[k], edgecolor="#999999", lw=0.4, label=lbl) for k, lbl in enumerate(intervals)]
            ax_map.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, -0.155), ncol=4, fontsize=7.8, frameon=False)

            # Right Top: All 4 River Q boundaries + Rain with red moving cursor
            ax_hyd.plot(h_bh, q_bh, color="#1d4ed8", lw=2.0, label="(1) Sông Ba Hạ (m³/s)")
            ax_hyd.plot(h_bt, q_bt, color="#dc2626", lw=1.7, label="(2) Hồ Sông Hinh (m³/s)")
            ax_hyd.plot(h_kl, q_kl, color="#0f766e", lw=1.6, ls="--", label="(3) Sông Kỳ Lộ (m³/s)")
            ax_hyd.plot(h_ta, q_ta, color="#7e22ce", lw=1.5, ls="-.", label="(4) Nhánh Tuy An (m³/s)")
            ax_hyd.axvline(t_cur, color="#e11d48", lw=2.2)
            q_bh_now = float(np.interp(t_cur, h_bh, q_bh))
            ax_hyd.plot([t_cur], [q_bh_now], marker="o", markersize=6.5, color="#e11d48")
            ax_hyd.set_xlim(0, 106)
            ax_hyd.set_ylim(0, 7500)
            ax_hyd.set_ylabel("Lưu lượng Q (m³/s)", fontsize=9.2)
            ax_hyd.set_title("Biên lưu lượng 4 nguồn sông & cường độ mưa ERA5", fontsize=10.2, fontweight="bold", color="#0f2a5f")
            ax_hyd.grid(color="#cbd5e1", alpha=0.5, lw=0.5)
            ax_hyd_r = ax_hyd.twinx()
            ax_hyd_r.bar(h_rn[mask_rn], r_mmh[mask_rn], width=0.85, color="#60a5fa", alpha=0.35, label="Mưa ERA5 (mm/h)")
            ax_hyd_r.set_ylim(0, 14)
            ax_hyd_r.set_ylabel("Mưa (mm/h)", fontsize=8.8, color="#2563eb")
            h1, l1 = ax_hyd.get_legend_handles_labels()
            h2, l2 = ax_hyd_r.get_legend_handles_labels()
            ax_hyd.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=7.2, frameon=True, facecolor="white", framealpha=0.92)

            # Right Bottom: Progressive Area & Volume growth up to current frame
            ax_gro.plot(times_h, ts_area03, color="#cbd5e1", lw=1.4, ls="--")
            ax_gro.plot(times_h[: idx + 1], ts_area03[: idx + 1], color="#1d4ed8", lw=2.4, label="Diện tích h > 0,3 m (km²)")
            ax_gro.plot(times_h[: idx + 1], ts_area10[: idx + 1], color="#0f766e", lw=2.0, label="Ngập sâu h > 1,0 m (km²)")
            ax_gro.axvline(102.0, color="#d97706", lw=1.3, ls=":", label="Mốc ảnh SAR (~102 h)")
            ax_gro.axvline(t_cur, color="#e11d48", lw=2.0)
            ax_gro.plot([t_cur], [ts_area03[idx]], marker="o", markersize=6.5, color="#e11d48")
            ax_gro.set_xlim(0, 106)
            ax_gro.set_ylim(0, 600)
            ax_gro.set_xlabel("Thời gian mô phỏng (giờ)", fontsize=9.2)
            ax_gro.set_ylabel("Diện tích ngập đất (km²)", fontsize=9.2)
            ax_gro.set_title(
                f"Diện tích h > 0,3 m: {fmt_vn(ts_area03[idx], 1)} km² · Thể tích: {fmt_vn(ts_vol[idx], 0)} triệu m³ · |U| kênh: {fmt_vn(ts_vchan[idx], 2)} m/s",
                fontsize=9.3, fontweight="bold", color="#0f2a5f",
            )
            ax_gro.grid(color="#cbd5e1", alpha=0.5, lw=0.5)
            ax_gro.legend(loc="upper left", fontsize=8.0, frameon=True, facecolor="white", framealpha=0.9)

            fig.suptitle(
                f"MÔ PHỎNG THỦY ĐỘNG LỰC 2D BG_Flood (GPU): LAN TRUYỀN SÓNG LŨ PHÚ YÊN (3h → 105h)\n{phase_label(t_cur)}",
                fontsize=12.0, fontweight="bold", color="#0f2a5f", y=0.965,
            )
            fp_full = FRAMES_FULL / f"frame_{idx:02d}.png"
            fig.savefig(fp_full, dpi=125, facecolor="white")
            plt.close(fig)
            full_frames_paths.append(fp_full)

            # ---- B. Lower Song Ba - Tuy Hoa Velocity & Unit Discharge Dashboard ----
            sub_h = hc[r0:r1, c0:c1]
            sub_u = uc[r0:r1, c0:c1]
            sub_v = vc[r0:r1, c0:c1]
            sub_s = sc[r0:r1, c0:c1]
            sub_q = qc[r0:r1, c0:c1]
            wet_inland = sub_valid & (~sea_mask) & (sub_h > 0.30)

            fig2, (ax_v, ax_q) = plt.subplots(1, 2, figsize=(12.8, 6.8), sharey=False)
            fig2.subplots_adjust(left=0.07, right=0.97, top=0.82, bottom=0.18, wspace=0.22)

            ax_v.imshow(sub_bg, origin="upper", extent=sub_ext, interpolation="nearest")
            v_plot = np.ma.masked_where(~wet_inland, np.clip(sub_s, 0.0, 3.0))
            im_v = ax_v.imshow(v_plot, origin="upper", extent=sub_ext, cmap=vel_cmap, vmin=0.0, vmax=2.5, alpha=0.95, interpolation="nearest")

            step = 24
            U_s = sub_u[::step, ::step]
            V_s = sub_v[::step, ::step]
            S_s = sub_s[::step, ::step]
            H_s = sub_h[::step, ::step]
            keep = wet_inland[::step, ::step] & (S_s > 0.30) & (H_s > 0.70)
            if keep.any():
                XX_s, YY_s = np.meshgrid(xx_full[::step], yy_full[::step])
                u_dir = U_s[keep] / np.maximum(S_s[keep], 1e-6)
                v_dir = V_s[keep] / np.maximum(S_s[keep], 1e-6)
                ax_v.quiver(
                    XX_s[keep], YY_s[keep], u_dir, v_dir,
                    color="white", scale=23, width=0.0052, headwidth=4.0, alpha=0.85, zorder=4,
                )
                ax_v.quiver(
                    XX_s[keep], YY_s[keep], u_dir, v_dir,
                    color="#0F172A", scale=23, width=0.0032, headwidth=3.6, alpha=0.95, zorder=5,
                )
            ax_v.plot(306.52, 1439.59, marker="^", markersize=7.5, color="#0b4f8a", markeredgecolor="white", markeredgewidth=0.9, zorder=6)
            ax_v.text(306.9, 1440.4, "Đập Đồng Cam", fontsize=8.3, fontweight="bold", color="#0f2a5f",
                      bbox={"facecolor": "white", "edgecolor": "#0b4f8a", "alpha": 0.90, "pad": 1.4}, zorder=6)
            ax_v.text(324.8, 1445.5, "Biển Đông", fontsize=8.5, style="italic", color="#3b5975")
            ax_v.set_title(f"(a) Vận tốc |U| (m/s) & hướng dòng tại t = {t_cur:.0f} h", fontsize=10.6, fontweight="bold", color="#0f2a5f")
            ax_v.set_xlabel("Tọa độ Đông UTM 49N (km)", fontsize=9.4)
            ax_v.set_ylabel("Tọa độ Bắc UTM 49N (km)", fontsize=9.4)
            ax_v.grid(color="#555555", alpha=0.18, lw=0.45)
            draw_north_arrow(ax_v, x_frac=0.92, y_frac=0.90, size=0.085)
            draw_scale_bar(ax_v, length_km=5.0, x_frac=0.955, y_frac=0.045)
            cb_v = fig2.colorbar(im_v, ax=ax_v, orientation="horizontal", fraction=0.052, pad=0.14, extend="max")
            cb_v.ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: fmt_vn(x, 1)))
            cb_v.set_label("Vận tốc dòng chảy |U| = √(u² + v²) (m/s)  [Xanh: chảy chậm/ứ đọng → Đỏ đậm: chảy xiết]", fontsize=8.3)

            ax_q.imshow(sub_bg, origin="upper", extent=sub_ext, interpolation="nearest")
            q_plot = np.ma.masked_where(~(wet_inland & (sub_q > 0.02)), np.clip(sub_q, 0.02, 30.0))
            im_q = ax_q.imshow(q_plot, origin="upper", extent=sub_ext, cmap="viridis", norm=LogNorm(vmin=0.05, vmax=25.0), alpha=0.94, interpolation="nearest")
            ax_q.plot(306.52, 1439.59, marker="^", markersize=7.5, color="#b91c1c", markeredgecolor="white", markeredgewidth=0.9, zorder=6)
            ax_q.text(324.8, 1445.5, "Biển Đông", fontsize=8.5, style="italic", color="#3b5975")
            ax_q.set_title(f"(b) Lưu lượng đơn vị q = h·|U| (m²/s) · TB kênh: {fmt_vn(ts_qchan[idx], 2)} m²/s", fontsize=10.6, fontweight="bold", color="#0f2a5f")
            ax_q.set_xlabel("Tọa độ Đông UTM 49N (km)", fontsize=9.4)
            ax_q.set_ylabel("Tọa độ Bắc UTM 49N (km)", fontsize=9.4)
            ax_q.grid(color="#555555", alpha=0.18, lw=0.45)
            draw_north_arrow(ax_q, x_frac=0.92, y_frac=0.90, size=0.085)
            draw_scale_bar(ax_q, length_km=5.0, x_frac=0.955, y_frac=0.045)
            cb_q = fig2.colorbar(im_q, ax=ax_q, orientation="horizontal", fraction=0.052, pad=0.14, extend="max")
            cb_q.set_label("Lưu lượng đơn vị dẫn dòng q = h·|U| (m²/s)", fontsize=8.8)

            fig2.suptitle(
                f"ĐỘNG LỰC HỌC DÒNG CHẢY HẠ LƯU SÔNG BA – ĐỒNG BẰNG TUY HÒA (Khung {idx+1}/35 · t = {t_cur:.0f} giờ)\n"
                f"Lưu lượng nguồn Ba Hạ: {fmt_vn(q_bh_now, 0)} m³/s · Vận tốc TB lòng dẫn: {fmt_vn(ts_vchan[idx], 2)} m/s · Diện tích ngập: {fmt_vn(ts_area03[idx], 1)} km²",
                fontsize=11.4, fontweight="bold", color="#0f2a5f", y=0.96,
            )
            fp_vel = FRAMES_VEL / f"vel_{idx:02d}.png"
            fig2.savefig(fp_vel, dpi=125, facecolor="white")
            plt.close(fig2)
            vel_frames_paths.append(fp_vel)

            frame_meta.append({
                "frame": idx + 1,
                "time_h": round(t_cur, 1),
                "phase": phase_label(t_cur),
                "area_03": round(ts_area03[idx], 2),
                "area_10": round(ts_area10[idx], 2),
                "vol_mm3": round(ts_vol[idx], 1),
                "v_chan": round(ts_vchan[idx], 3),
                "q_chan": round(ts_qchan[idx], 3),
                "q_baha": round(q_bh_now, 0),
            })

    gif_full = OUT_DIR / "Mo_phong_lan_truyen_lu_PhuYen_3h_105h.gif"
    mp4_full = OUT_DIR / "Mo_phong_lan_truyen_lu_PhuYen_3h_105h.mp4"
    gif_vel = OUT_DIR / "Mo_phong_dong_chay_van_toc_TuyHoa_3h_105h.gif"
    mp4_vel = OUT_DIR / "Mo_phong_dong_chay_van_toc_TuyHoa_3h_105h.mp4"

    encode_gif_and_mp4(full_frames_paths, gif_full, mp4_full)
    encode_gif_and_mp4(vel_frames_paths, gif_vel, mp4_vel)

    # Build Interactive Self-Contained HTML5 Scrubber for Defense Live Q&A
    def to_b64_webp(p: Path) -> str:
        with Image.open(p) as im:
            buf = io.BytesIO()
            im.save(buf, format="WEBP", quality=82)
            return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("ascii")

    b64_full = [to_b64_webp(p) for p in full_frames_paths]
    b64_vel = [to_b64_webp(p) for p in vel_frames_paths]

    html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Trình chiếu Mô phỏng Thủy động lực 2D Phú Yên (3h – 105h)</title>
<style>
  body {{ margin:0; font-family:'Segoe UI',system-ui,sans-serif; background:#0f172a; color:#f8fafc; display:flex; flex-direction:column; height:100vh; }}
  header {{ background:#1e293b; padding:10px 20px; display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid #334155; }}
  header h1 {{ font-size:17px; margin:0; color:#e2e8f0; }}
  .tabs {{ display:flex; gap:8px; }}
  .tab {{ padding:7px 14px; border-radius:6px; border:1px solid #475569; background:#0f172a; color:#cbd5e1; cursor:pointer; font-weight:600; font-size:13px; }}
  .tab.active {{ background:#2563eb; border-color:#3b82f6; color:#ffffff; }}
  main {{ flex:1; display:flex; align-items:center; justify-content:center; padding:10px; overflow:hidden; }}
  #viewer {{ max-width:100%; max-height:100%; border-radius:8px; box-shadow:0 10px 30px rgba(0,0,0,0.45); background:#fff; }}
  footer {{ background:#1e293b; padding:12px 24px; border-top:1px solid #334155; display:flex; flex-direction:column; gap:8px; }}
  .controls {{ display:flex; align-items:center; gap:12px; flex-wrap:wrap; }}
  button.ctrl {{ padding:7px 14px; border-radius:6px; border:none; background:#2563eb; color:#fff; font-weight:600; cursor:pointer; font-size:13px; }}
  button.jump {{ padding:5px 10px; border-radius:5px; border:1px solid #475569; background:#0f172a; color:#e2e8f0; cursor:pointer; font-size:12px; }}
  button.jump:hover {{ border-color:#60a5fa; color:#93c5fd; }}
  input[type=range] {{ flex:1; min-width:220px; accent-color:#3b82f6; cursor:pointer; }}
  .readout {{ font-size:13px; color:#93c5fd; font-weight:600; min-width:260px; text-align:right; }}
</style>
</head>
<body>
<header>
  <h1>MÔ PHỎNG THỦY ĐỘNG LỰC 2D BG_Flood (GPU) — TRẬN LŨ PHÚ YÊN THÁNG 11/2021</h1>
  <div class="tabs">
    <button class="tab active" id="tabFull" onclick="setMode('full')">1. Lan truyền độ sâu toàn miền (63×63 km)</button>
    <button class="tab" id="tabVel" onclick="setMode('vel')">2. Vận tốc |U| & Lưu lượng đơn vị hạ lưu sông Ba</button>
  </div>
</header>
<main>
  <img id="viewer" src="" alt="Khung mô phỏng">
</main>
<footer>
  <div class="controls">
    <button class="ctrl" id="btnPlay" onclick="togglePlay()">⏸ Tạm dừng</button>
    <select id="selSpeed" onchange="updateSpeed()" style="padding:6px;border-radius:5px;background:#0f172a;color:#fff;border:1px solid #475569;">
      <option value="500">Tốc độ 0.5×</option>
      <option value="260" selected>Tốc độ 1.0×</option>
      <option value="130">Tốc độ 2.0×</option>
    </select>
    <input type="range" id="slider" min="0" max="34" value="0" oninput="onScrub(this.value)">
    <div class="readout" id="lblInfo"></div>
  </div>
  <div class="controls">
    <span style="font-size:12px;color:#94a3b8;">Nhảy nhanh tới mốc:</span>
    <button class="jump" onclick="jumpTo(0)">3h (Khởi đầu)</button>
    <button class="jump" onclick="jumpTo(4)">15h (Đỉnh Hồ Sông Hinh)</button>
    <button class="jump" onclick="jumpTo(18)">57h (Tràn rộng đồng bằng)</button>
    <button class="jump" onclick="jumpTo(27)">84h (Tích nước cận đỉnh)</button>
    <button class="jump" onclick="jumpTo(33)">102h (Đối chiếu SAR)</button>
    <button class="jump" onclick="jumpTo(34)">105h (Xả mạnh Ba Hạ)</button>
  </div>
</footer>
<script>
const FULL = {json.dumps(b64_full)};
const VEL = {json.dumps(b64_vel)};
const META = {json.dumps(frame_meta, ensure_ascii=False)};
let mode = 'full', idx = 0, playing = true, timer = null, delay = 260;

function render() {{
  document.getElementById('viewer').src = (mode === 'full' ? FULL : VEL)[idx];
  document.getElementById('slider').value = idx;
  const m = META[idx];
  document.getElementById('lblInfo').textContent = `Khung ${{m.frame}}/35 · t = ${{m.time_h}}h · Ngập: ${{m.area_03}} km² · q kênh: ${{m.q_chan}} m²/s`;
}}
function step() {{
  idx = (idx + 1) % 35;
  render();
  const wait = (idx === 33 || idx === 34) ? delay * 4 : delay;
  if (playing) timer = setTimeout(step, wait);
}}
function togglePlay() {{
  playing = !playing;
  document.getElementById('btnPlay').textContent = playing ? '⏸ Tạm dừng' : '▶ Phát tiếp';
  if (playing) step(); else clearTimeout(timer);
}}
function updateSpeed() {{
  delay = parseInt(document.getElementById('selSpeed').value, 10);
}}
function onScrub(v) {{
  playing = false; clearTimeout(timer);
  document.getElementById('btnPlay').textContent = '▶ Phát tiếp';
  idx = parseInt(v, 10); render();
}}
function jumpTo(v) {{ onScrub(v); }}
function setMode(m) {{
  mode = m;
  document.getElementById('tabFull').classList.toggle('active', m === 'full');
  document.getElementById('tabVel').classList.toggle('active', m === 'vel');
  render();
}}
render();
timer = setTimeout(step, delay);
</script>
</body>
</html>
"""
    html_out = OUT_DIR / "Trinh_Chieu_Mo_Phong_Lan_Truyen_Lu.html"
    html_out.write_text(html, encoding="utf-8")
    (OUT_DIR / "animation_manifest.json").write_text(json.dumps({
        "frames": 35,
        "gif_full": str(gif_full),
        "mp4_full": str(mp4_full),
        "gif_vel": str(gif_vel),
        "mp4_vel": str(mp4_vel),
        "html_player": str(html_out),
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print("[OK] Generated 35-frame GIFs, MP4s, and HTML5 interactive player!")


if __name__ == "__main__":
    main()
