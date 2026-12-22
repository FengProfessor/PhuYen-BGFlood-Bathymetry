# -*- coding: utf-8 -*-
r"""
Generate publication-grade English Matplotlib charts (Arial font, 500 DPI) and compose
multi-panel VJES figures directly from verified thesis rasters, CSVs, Excel workbooks,
and ground_truth_metrics.json:
  - Figure 3.jpg : Cosine bathymetry profile, coastal floor clamp, Ba River cross-section, synthetic benchmark
  - Figure 4.jpg : Composite of PyQGIS Fig 4a (domain + 4 boxes) + hydrographs & ERA5 x2.0 rainfall
  - Figure 5.jpg : Composite of PyQGIS Fig 5a (bed lowering map) + histogram + PyQGIS Fig 5c-d (Tuy Hoa diffs)
  - Figure 6.jpg : Domain-wide inundated land area comparison across 7 flood-depth thresholds (BASE vs. CENTRAL)
  - Figure 7.jpg : Composite of PyQGIS 6 flood stages + 35-frame inundation area & reduction curves
  - Figure 10.jpg: Independent published field validation (4-district RTK comparison & 20 surveyed flood marks)
"""
from __future__ import annotations

import csv
import json
import os
os.environ["GDAL_PAM_ENABLED"] = "NO"
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import openpyxl
from PIL import Image
import rasterio

OUT_ROOT = Path(os.environ.get("VJES_OUT_ROOT", str(Path(__file__).resolve().parents[1] / "output")))
SUB_DIR = Path(os.environ.get("VJES_FIGURES_DIR", str(OUT_ROOT / "figures")))
WORK_DIR = OUT_ROOT / "work_figs"

GIS_DIR = Path(os.environ.get("PHUYEN_GIS_DIR", str(OUT_ROOT / "gis_data")))
FIN_DIR = Path(os.environ.get("PHUYEN_SIM_DIR", str(OUT_ROOT / "sim_outputs")))
HAND_DIR = Path(os.environ.get("PHUYEN_HAND_DIR", str(OUT_ROOT / "hand_outputs")))

DPI = 500

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial"],
    "mathtext.fontset": "custom",
    "mathtext.rm": "Arial",
    "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold",
    "axes.edgecolor": "#222222",
    "axes.linewidth": 0.9,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "xtick.color": "#111111",
    "ytick.color": "#111111",
    "text.color": "#111111",
    "axes.grid": True,
    "grid.color": "#E5E5E5",
    "grid.linewidth": 0.45,
    "grid.linestyle": "-",
    "axes.axisbelow": True,
    "legend.fancybox": False,
    "legend.edgecolor": "#333333",
    "legend.framealpha": 1.0,
    "patch.linewidth": 0.65,
    "savefig.facecolor": "white",
    "savefig.edgecolor": "white",
})


def open_rgb_white(path: Path) -> Image.Image:
    im = Image.open(path)
    if im.mode in ("RGBA", "LA") or ("transparency" in im.info):
        rgba = im.convert("RGBA")
        bg = Image.new("RGB", rgba.size, (255, 255, 255))
        bg.paste(rgba, mask=rgba.split()[3])
        return bg
    return im.convert("RGB")


def fit_print_size(im: Image.Image, dpi: int = DPI, max_w_cm: float = 18.0, max_h_cm: float = 23.5) -> Image.Image:
    """Scale artwork cleanly to VJES A4 print dimensions (<=18.0 x 23.5 cm) at target DPI."""
    max_w_px = int(round(max_w_cm / 2.54 * dpi))
    max_h_px = int(round(max_h_cm / 2.54 * dpi))
    scale = min(max_w_px / im.width, max_h_px / im.height, 1.0)
    if scale < 0.999:
        new_sz = (int(round(im.width * scale)), int(round(im.height * scale)))
        return im.resize(new_sz, Image.Resampling.LANCZOS)
    return im


def save_jpeg_500(fig: plt.Figure, out_jpg: Path):
    tmp = out_jpg.with_suffix(".tmp_mpl.png")
    fig.savefig(tmp, dpi=DPI, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    im = fit_print_size(open_rgb_white(tmp), dpi=DPI)
    im.save(out_jpg, format="JPEG", quality=95, subsampling=0, dpi=(DPI, DPI))
    tmp.unlink(missing_ok=True)
    print(f"[MPL JPEG 500dpi] {out_jpg.name}: {im.size}")


def save_png_500(fig: plt.Figure, out_png: Path):
    fig.savefig(out_png, dpi=DPI, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    im = Image.open(out_png)
    print(f"[MPL PNG  500dpi] {out_png.name}: {im.size}")


def add_corner_tag(im: Image.Image, text: str) -> Image.Image:
    # Not needed when QGIS/MPL already draws panel titles; helper reserved
    return im


def resize_to_width(im: Image.Image, target_w: int) -> Image.Image:
    if im.width == target_w:
        return im
    new_h = int(round(im.height * target_w / im.width))
    return im.resize((target_w, new_h), Image.Resampling.LANCZOS)


def resize_to_height(im: Image.Image, target_h: int) -> Image.Image:
    if im.height == target_h:
        return im
    new_w = int(round(im.width * target_h / im.height))
    return im.resize((new_w, target_h), Image.Resampling.LANCZOS)


# ==============================================================================
# FIGURE 3: BATHYMETRY CORRECTION METHOD & SYNTHETIC VERIFICATION (2x2, 500 DPI)
# ==============================================================================
def build_fig3_method_and_benchmark():
    fig, axes = plt.subplots(2, 2, figsize=(11.2, 8.2), gridspec_kw={"hspace": 0.34, "wspace": 0.25})
    ax_a, ax_b, ax_c, ax_d = axes.ravel()

    # (a) Raised-cosine weighting function w(s) vs linear V-channel
    s_norm = np.linspace(-1.0, 1.0, 201)
    w_cos = np.cos(0.5 * np.pi * np.clip(np.abs(s_norm), 0.0, 1.0)) ** 2
    w_tri = 1.0 - np.abs(s_norm)
    w_flat = np.where(np.abs(s_norm) <= 0.999, 1.0, 0.0)
    ax_a.plot(s_norm, w_cos, color="#1F4E79", lw=2.3, label=r"Raised-cosine $w(s)=\cos^2(\frac{\pi}{2}|s|/(W/2))$")
    ax_a.plot(s_norm, w_tri, color="#C55A11", lw=1.6, ls="--", label="Linear V-shaped reference")
    ax_a.plot(s_norm, w_flat, color="#7F7F7F", lw=1.4, ls=":", label="Flat-bottom box excavation")
    ax_a.fill_between(s_norm, 0, w_cos, color="#1F4E79", alpha=0.10)
    ax_a.set_xlim(-1.05, 1.05)
    ax_a.set_ylim(-0.04, 1.15)
    ax_a.set_xlabel(r"Normalized transverse distance from centerline, $s\ /\ (W/2)$", fontsize=9.5)
    ax_a.set_ylabel(r"Normalized lowering weight, $w(s)$", fontsize=9.5)
    ax_a.set_title("(a) Transverse channel-carving weighting profile", fontsize=10.2, fontweight="bold", pad=7)
    ax_a.legend(loc="lower center", fontsize=8.0, frameon=True, fancybox=False, edgecolor="#333333", framealpha=1.0)
    ax_a.tick_params(labelsize=8.8)

    # (b) Coastal bed-elevation floor clamp (-3.50 m vs minmask -4.00 m)
    z0 = np.linspace(-4.5, 3.0, 151)
    dz_raw = 2.0
    z_floor = -3.50
    z_unclamped = z0 - dz_raw
    z_clamped = np.minimum(z0, np.maximum(z0 - dz_raw, z_floor))
    ax_b.plot(z0, z0, color="#666666", lw=1.3, ls=":", label="Original DEM elevation ($z_{raw}$)")
    ax_b.plot(z0, z_unclamped, color="#C00000", lw=1.7, ls="--", label="Unclamped carving ($z_{raw} - 2.0$ m)")
    ax_b.plot(z0, z_clamped, color="#1F4E79", lw=2.3, label="Clamped bed ($z_{floor} = -3.50$ m)")
    ax_b.axhline(-3.50, color="#00695C", lw=1.3, ls="-.", label="Safety floor ($-3.50$ m)")
    ax_b.axhline(-4.00, color="#B71C1C", lw=1.4, ls="-", label="BG_Flood minmask ($-4.00$ m)")
    ax_b.axhspan(-5.5, -4.0, color="#FFCDD2", alpha=0.35)
    ax_b.text(-1.60, -4.75, "Solver deactivation zone (< −4.00 m)", fontsize=8.0, color="#B71C1C", fontweight="bold")
    ax_b.set_xlim(-4.5, 3.0)
    ax_b.set_ylim(-5.5, 3.2)
    ax_b.set_xlabel("Original Copernicus DEM elevation, $z_{raw}$ (m)", fontsize=9.5)
    ax_b.set_ylabel("Modified bed elevation, $z_{new}$ (m)", fontsize=9.5)
    ax_b.set_title("(b) Coastal safety floor clamp (−3.50 m)", fontsize=10.2, fontweight="bold", pad=7)
    ax_b.legend(loc="upper left", fontsize=7.6, frameon=True, fancybox=False, edgecolor="#333333", framealpha=1.0)
    ax_b.tick_params(labelsize=8.8)

    # (c) Real Lower Ba River cross-section at Easting 314.1 km (col 1470, rows 1130..1166)
    with rasterio.open(GIS_DIR / "PhuYen_DEM_30m_V48_BASE_COPERNICUS.tif") as sb, \
         rasterio.open(GIS_DIR / "PhuYen_DEM_30m_V48_66Cuts_Plus_V49_Method1_ScopeB1_41Reaches_CENTRAL.tif") as sc, \
         rasterio.open(FIN_DIR / "comparison/CENTRAL_wse_t102h.tif") as sw:
        zb_b = sb.read(1)
        zb_c = sc.read(1)
        zs_c = sw.read(1)
    col_cut = 1470
    rows_idx = np.arange(1130, 1167)
    dist_m = (rows_idx - 1130) * 30.0
    b_prof = zb_b[rows_idx, col_cut]
    c_prof = zb_c[rows_idx, col_cut]
    w_prof = zs_c[rows_idx, col_cut]
    ax_c.fill_between(dist_m, c_prof, b_prof, where=(b_prof > c_prof), color="#90CAF9", alpha=0.55, label="Excavated channel cross-section")
    ax_c.plot(dist_m, b_prof, color="#C00000", lw=2.0, ls="--", label="BASE Copernicus DEM (water surface)")
    ax_c.plot(dist_m, c_prof, color="#1F4E79", lw=2.2, label="CENTRAL cosine-carved bed (max −1.65 m)")
    ax_c.plot(dist_m, w_prof, color="#1565C0", lw=1.7, ls=":", label=r"102 h water surface (CENTRAL, $\eta$)")
    ax_c.set_xlim(0, 1080)
    ax_c.set_ylim(0, 9.6)
    ax_c.set_xlabel("North-to-South distance across Lower Ba River at E = 314.1 km (m)", fontsize=9.2)
    ax_c.set_ylabel("Elevation (m)", fontsize=9.5)
    ax_c.set_title("(c) Representative Lower Ba River cross-section", fontsize=10.2, fontweight="bold", pad=7)
    ax_c.legend(loc="upper center", ncol=2, fontsize=7.3, frameon=True, fancybox=False, edgecolor="#333333", framealpha=1.0)
    ax_c.tick_params(labelsize=8.8)

    # (d) Synthetic 8,192-cell benchmark verification (RMSE & IoU)
    cats = [
        "Flat-bottom\n2.0 m box\n(1.79×10$^6$ m³)",
        "Flat-bottom\nequal vol.\n(0.90×10$^6$ m³)",
        "Cosine\nequal vol.\n(0.90×10$^6$ m³)",
        "Weir test:\nunprotected\n(0.90×10$^6$ m³)",
        "Weir test:\n24-cell lock\n(0.89×10$^6$ m³)",
    ]
    rmse_vals = [0.1750, 0.1753, 0.0801, 0.1878, 0.0746]
    # Exact verified IoU values from ablation_summary.json: [0.6000, 0.6000, 0.7500, 0.5042, 0.8469]
    x = np.arange(len(cats))
    bar_colors = ["#A6A6A6", "#D97724", "#1F4E79", "#C0504D", "#2E7D32"]
    ax_d.bar(x, rmse_vals, width=0.52, color=bar_colors, edgecolor="#222222", linewidth=0.7, zorder=3)
    for bi, val in enumerate(rmse_vals):
        ax_d.text(bi, val + 0.005, f"{val:.4f}", ha="center", va="bottom", fontsize=8.0, fontweight="bold")
    ax_d.annotate("−54.33%\nIoU 0.60→0.75", xy=(2, 0.102), xytext=(2, 0.160),
                  ha="center", fontsize=6.9, fontweight="bold", color="#1F4E79",
                  arrowprops=dict(arrowstyle="->", color="#1F4E79", lw=1.1))
    ax_d.annotate("−60.28%\nIoU 0.50→0.85", xy=(4, 0.097), xytext=(4, 0.155),
                  ha="center", fontsize=6.9, fontweight="bold", color="#2E7D32",
                  arrowprops=dict(arrowstyle="->", color="#2E7D32", lw=1.1))
    ax_d.axvline(2.5, color="#555555", lw=0.9, ls="--")
    ax_d.text(1.0, 0.219, "Channel profile\nshape test", ha="center", fontsize=8.0, style="italic", color="#333333")
    ax_d.text(3.5, 0.219, "Transverse weir\nprotection test", ha="center", fontsize=8.0, style="italic", color="#333333")
    ax_d.set_xticks(x)
    ax_d.set_xticklabels(cats, fontsize=7.3)
    ax_d.set_xlim(-0.55, 4.65)
    ax_d.set_ylim(0, 0.252)
    ax_d.set_ylabel(r"Water-depth RMSE at $t$ = 3,600 s (m)", fontsize=9.5)
    ax_d.set_title("(d) Synthetic 8,192-cell benchmark verification", fontsize=10.2, fontweight="bold", pad=7)
    ax_d.tick_params(axis="y", labelsize=8.8)

    save_jpeg_500(fig, SUB_DIR / "Figure 3.jpg")


# ==============================================================================
# FIGURE 4: DOMAIN SETUP (4a) + HYDROGRAPHS & ERA5 RAINFALL (4b, 4c)
# ==============================================================================
def build_fig4_domain_and_forcing():
    wb = openpyxl.load_workbook(HAND_DIR / "excel_work/Do_Thi_Bien_Thuy_Van_112021_20261126.xlsx", data_only=True)
    ws = wb.active
    t_h, q1, q2, q3, q4, rain_h, rain_cum = [], [], [], [], [], [], []
    for row in list(ws.iter_rows(values_only=True))[1:]:
        if row[0] is None:
            continue
        t_h.append(float(row[0]))
        q1.append(float(row[1]))
        q2.append(float(row[2]))
        q3.append(float(row[3]))
        q4.append(float(row[4]))
        rain_h.append(float(row[5]))
        rain_cum.append(float(row[6]))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 3.85), gridspec_kw={"wspace": 0.26})

    # (b) Four river inflow hydrographs
    ax1.plot(t_h, q1, color="#C00000", lw=2.1, label=r"(1) Song Ba Ha (553.1 $\times\ 10^6$ m³)")
    ax1.plot(t_h, q2, color="#1F4E79", lw=2.0, label=r"(2) Song Hinh Res. (814.4 $\times\ 10^6$ m³)")
    ax1.plot(t_h, q3, color="#2E7D32", lw=1.7, ls="--", label=r"(3) Ky Lo River (200.2 $\times\ 10^6$ m³)")
    ax1.plot(t_h, q4, color="#BF9000", lw=1.7, ls="-.", label=r"(4) Tuy An Trib. (143.2 $\times\ 10^6$ m³)")
    ax1.axvline(101.6, color="#444444", lw=1.2, ls=":")
    ax1.text(99.8, 6950, "Sentinel-1A\n(101.6 h)", ha="right", va="top", fontsize=7.8, color="#333333")
    ax1.set_xlim(0, 106)
    ax1.set_ylim(0, 7500)
    ax1.set_xticks(np.arange(0, 106, 15))
    ax1.set_xlabel("Simulation time from 00:00 ICT Nov 26, 2021 (h)", fontsize=9.2)
    ax1.set_ylabel("River inflow discharge, $Q$ (m³/s)", fontsize=9.2)
    ax1.set_title("(b) Inflow hydrographs at four river source boxes", fontsize=9.8, fontweight="bold", pad=6)
    ax1.legend(loc="upper left", fontsize=7.8, frameon=True, fancybox=False, edgecolor="#333333", framealpha=1.0)
    ax1.tick_params(labelsize=8.6)

    # (c) ERA5 x2.0 hourly & cumulative rainfall
    ax2.bar(t_h, rain_h, width=0.85, color="#5B9BD5", edgecolor="#2E75B6", linewidth=0.3, alpha=0.85, label="Hourly rainfall (mm/h)")
    ax2.set_xlim(0, 106)
    ax2.set_ylim(0, 10.2)
    ax2.set_xticks(np.arange(0, 106, 15))
    ax2.set_xlabel("Simulation time from 00:00 ICT Nov 26, 2021 (h)", fontsize=9.2)
    ax2.set_ylabel("Hourly rainfall intensity (mm/h)", fontsize=9.2, color="#1F4E79")
    ax2.tick_params(axis="y", labelcolor="#1F4E79", labelsize=8.6)
    ax2.tick_params(axis="x", labelsize=8.6)

    ax2r = ax2.twinx()
    ax2r.grid(False)
    ax2r.plot(t_h, rain_cum, color="#C00000", lw=2.1, label="Cumulative rainfall (mm)")
    ax2r.set_ylim(0, 400)
    ax2r.set_ylabel("Cumulative rainfall (mm)", fontsize=9.2, color="#C00000")
    ax2r.tick_params(axis="y", labelcolor="#C00000", labelsize=8.6)
    ax2.axvline(101.6, color="#444444", lw=1.2, ls=":")
    ax2r.annotate("344.71 mm\n(105 h)", xy=(105, 344.71), xytext=(82, 355),
                  fontsize=7.9, fontweight="bold", color="#C00000",
                  arrowprops=dict(arrowstyle="->", color="#C00000", lw=1.0))
    ax2.set_title("(c) Bias-adjusted ERA5 (×2.0) hourly and cumulative rainfall", fontsize=9.8, fontweight="bold", pad=6)
    h1, l1 = ax2.get_legend_handles_labels()
    h2, l2 = ax2r.get_legend_handles_labels()
    ax2.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=7.8, frameon=True, fancybox=False, edgecolor="#333333", framealpha=1.0)

    p_bc = WORK_DIR / "fig4bc_forcing_charts.png"
    save_png_500(fig, p_bc)

    # Compose (a) PyQGIS domain map on top + (b)-(c) below
    im_a = open_rgb_white(WORK_DIR / "fig4a_domain_4rivers.png")
    im_bc = open_rgb_white(p_bc)
    # Add compact "(a) 63 x 63 km computational domain, boundary types, and four inflow boxes" header above im_a
    fig_hdr, ax_h = plt.subplots(figsize=(11.4, 0.34))
    ax_h.axis("off")
    ax_h.text(0.5, 0.35, "(a) Computational domain (63 × 63 km), boundary conditions, and four area-discharge river inflow boxes",
              ha="center", va="center", fontsize=10.5, fontweight="bold")
    p_hdr = WORK_DIR / "_tmp_fig4_hdr.png"
    save_png_500(fig_hdr, p_hdr)
    im_hdr = open_rgb_white(p_hdr)

    target_w = im_a.width
    im_hdr_r = resize_to_width(im_hdr, target_w)
    im_bc_r = resize_to_width(im_bc, target_w)
    gap = 45
    pad = 40
    total_h = pad * 2 + im_hdr_r.height + im_a.height + gap + im_bc_r.height
    canvas = Image.new("RGB", (target_w + pad * 2, total_h), (255, 255, 255))
    y = pad
    canvas.paste(im_hdr_r, (pad, y)); y += im_hdr_r.height
    canvas.paste(im_a, (pad, y)); y += im_a.height + gap
    canvas.paste(im_bc_r, (pad, y))
    canvas = fit_print_size(canvas, dpi=DPI)
    canvas.save(SUB_DIR / "Figure 4.jpg", format="JPEG", quality=95, subsampling=0, dpi=(DPI, DPI))
    p_hdr.unlink(missing_ok=True)
    print(f"[COMPOSITE JPEG 500dpi] Figure 4.jpg: {canvas.size}")


# ==============================================================================
# FIGURE 5: BED LOWERING MAP (5a) + HISTOGRAM (5b) + TUY HOA DELTA-H / ETA (5c-d)
# ==============================================================================
def build_fig5_bathymetry_impact():
    with rasterio.open(FIN_DIR / "comparison/bed_lowering_base_minus_central.tif") as s_low:
        low_arr = s_low.read(1)
    vals = low_arr[np.isfinite(low_arr) & (low_arr > 0.01)]
    edges = np.linspace(0.0, 1.70, 18)
    counts, _ = np.histogram(vals, bins=edges)

    fig, ax = plt.subplots(figsize=(4.9, 4.7))
    x_pos = np.arange(len(counts))
    ax.bar(x_pos, counts, width=0.80, color="#1F4E79", edgecolor="#0F2A43", linewidth=0.6, zorder=3)
    lbls = ["0.01–0.1"] + [f"{edges[i]:.1f}–{edges[i+1]:.1f}" for i in range(1, len(counts))]
    ax.set_xticks(x_pos)
    ax.set_xticklabels(lbls, rotation=45, ha="right", fontsize=8.0)
    ax.set_ylim(0, 2950)
    ax.set_xlabel("River-bed lowering class, |Δ$z$| (m)", fontsize=9.8)
    ax.set_ylabel("Number of 30 m grid cells", fontsize=9.8)
    ax.set_title("(b) Bed-lowering distribution (17,373 cells > 1 cm)", fontsize=10.4, fontweight="bold", pad=8)
    stats_txt = (
        f"N = {len(vals):,} cells (15.64 km²)\n"
        f"Mean = {vals.mean():.3f} m\n"
        f"Median = {np.median(vals):.3f} m\n"
        f"Max = {vals.max():.3f} m\n"
        "Total vol. (18,385 cells) = 10.20 × 10$^6$ m³"
    )
    ax.text(0.97, 0.95, stats_txt, transform=ax.transAxes, ha="right", va="top", fontsize=8.4, color="#111111")
    ax.tick_params(axis="y", labelsize=8.8)

    p_hist = WORK_DIR / "fig5b_bed_hist.png"
    save_png_500(fig, p_hist)

    im_a = open_rgb_white(WORK_DIR / "fig5a_bed_lowering_map.png")
    im_b = open_rgb_white(p_hist)
    im_cd = open_rgb_white(WORK_DIR / "fig5cd_zoom_diff_pair.png")

    # Assemble top row (5a + 5b) matching width of bottom row (5cd)
    target_w = im_cd.width
    gap_h = 55
    gap_v = 55
    pad = 40
    # Match heights of a and b first, then scale combined top row to target_w
    h_ref = max(im_a.height, im_b.height)
    a_s = resize_to_height(im_a, h_ref)
    b_s = resize_to_height(im_b, h_ref)
    top_raw = Image.new("RGB", (a_s.width + gap_h + b_s.width, h_ref), (255, 255, 255))
    top_raw.paste(a_s, (0, 0))
    top_raw.paste(b_s, (a_s.width + gap_h, 0))
    top_r = resize_to_width(top_raw, target_w)

    canvas = Image.new("RGB", (target_w + pad * 2, pad * 2 + top_r.height + gap_v + im_cd.height), (255, 255, 255))
    canvas.paste(top_r, (pad, pad))
    canvas.paste(im_cd, (pad, pad + top_r.height + gap_v))
    canvas = fit_print_size(canvas, dpi=DPI)
    canvas.save(SUB_DIR / "Figure 5.jpg", format="JPEG", quality=95, subsampling=0, dpi=(DPI, DPI))
    print(f"[COMPOSITE JPEG 500dpi] Figure 5.jpg: {canvas.size}")


# ==============================================================================
# FIGURE 6: 4-STAGE PROPAGATION (6a-d) + 35-FRAME INUNDATION CURVES (6e, 6f)
# ==============================================================================
def build_fig6_propagation_and_ts():
    with (FIN_DIR / "comparison/timeseries.csv").open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    t_b = np.array([float(r["time_h"]) for r in rows if r["run"] == "BASE"])
    a_b = np.array([float(r["land_area_gt_0.3_m_km2"]) for r in rows if r["run"] == "BASE"])
    a_c = np.array([float(r["land_area_gt_0.3_m_km2"]) for r in rows if r["run"] == "CENTRAL"])
    diff = a_c - a_b

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 3.85), gridspec_kw={"wspace": 0.24})

    ax1.plot(t_b, a_b, color="#C55A11", lw=2.2, label="BASE (unmodified DEM)")
    ax1.plot(t_b, a_c, color="#1F4E79", lw=2.1, ls="--", label="CENTRAL (cosine-carved DEM)")
    for tm in (15, 30, 39, 57, 84, 102):
        idx = int(np.argmin(np.abs(t_b - tm)))
        ax1.scatter([t_b[idx]], [a_c[idx]], color="#1F4E79", s=26, zorder=5)
        ax1.axvline(t_b[idx], color="#BBBBBB", lw=0.8, ls=":")
    ax1.set_xlim(0, 108)
    ax1.set_ylim(0, 600)
    ax1.set_xticks(np.arange(0, 106, 15))
    ax1.set_xlabel("Simulation time from 00:00 ICT Nov 26, 2021 (h)", fontsize=9.2)
    ax1.set_ylabel("Inundated land area, $h$ > 0.3 m (km²)", fontsize=9.2)
    ax1.set_title("(g) Inundated land area evolution (35 frames, 3–105 h)", fontsize=9.8, fontweight="bold", pad=6)
    ax1.legend(loc="upper left", fontsize=8.2, frameon=True, fancybox=False, edgecolor="#333333", framealpha=1.0)
    ax1.tick_params(labelsize=8.6)

    ax2.axhline(0, color="#444444", lw=0.9)
    ax2.fill_between(t_b, 0, diff, where=(diff < 0), color="#1F4E79", alpha=0.16)
    ax2.plot(t_b, diff, color="#1F4E79", lw=1.9, marker="o", ms=3.2)
    ax2.annotate("−4.99 km² (102 h)", xy=(102, diff[-2] + 0.14), xytext=(82, -1.55),
                 ha="center", fontsize=8.2, fontweight="bold", color="#1F4E79",
                 arrowprops=dict(arrowstyle="->", color="#1F4E79", lw=1.1))
    ax2.set_xlim(0, 108)
    ax2.set_ylim(-5.8, 0.8)
    ax2.set_xticks(np.arange(0, 106, 15))
    ax2.set_xlabel("Simulation time from 00:00 ICT Nov 26, 2021 (h)", fontsize=9.2)
    ax2.set_ylabel("Area difference, CENTRAL − BASE (km²)", fontsize=9.2)
    ax2.set_title("(h) Inundation area difference (CENTRAL − BASE)", fontsize=9.8, fontweight="bold", pad=6)
    ax2.tick_params(labelsize=8.6)

    p_ef = WORK_DIR / "fig6gh_timeseries.png"
    save_png_500(fig, p_ef)

    im_top = open_rgb_white(WORK_DIR / "fig6abcdef_6stages.png")
    im_bot = resize_to_width(open_rgb_white(p_ef), im_top.width)
    pad = 40
    gap = 50
    canvas = Image.new("RGB", (im_top.width + pad * 2, pad * 2 + im_top.height + gap + im_bot.height), (255, 255, 255))
    canvas.paste(im_top, (pad, pad))
    canvas.paste(im_bot, (pad, pad + im_top.height + gap))
    canvas = fit_print_size(canvas, dpi=DPI)
    canvas.save(SUB_DIR / "Figure 7.jpg", format="JPEG", quality=95, subsampling=0, dpi=(DPI, DPI))
    print(f"[COMPOSITE JPEG 500dpi] Figure 7.jpg: {canvas.size}")


# ==============================================================================
# FIGURE 6: 7-THRESHOLD FLOODED AREA COMPARISON BASE VS CENTRAL (500 DPI JPEG)
# ==============================================================================
def build_fig6_7thresh_diff():
    from matplotlib.ticker import FuncFormatter

    thresh_lbls = ["0.1", "0.3", "0.5", "1.0", "2.0", "3.0", "5.0"]
    area_base = np.array([678.91, 537.44, 449.28, 311.27, 182.96, 113.04, 48.62])
    area_cent = np.array([675.32, 532.45, 443.77, 307.87, 181.16, 111.92, 48.26])
    diff_km2 = area_cent - area_base
    diff_pct = np.array([-0.53, -0.93, -1.23, -1.09, -0.98, -0.99, -0.74])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.08, 3.55), gridspec_kw={"wspace": 0.28, "width_ratios": [1.10, 1.0]})
    x = np.arange(len(thresh_lbls))
    w = 0.37

    ax1.bar(x - w / 2, area_base, width=w, color="#C55A11", edgecolor="#7B3608", lw=0.5, label="BASE (unmodified DEM)")
    ax1.bar(x + w / 2, area_cent, width=w, color="#1F4E79", edgecolor="#0F2A43", lw=0.5, label="CENTRAL (cosine-carved)")
    for i in range(len(x)):
        ax1.text(
            x[i], area_base[i] + 12.0,
            f"{area_base[i]:.1f}\n({area_cent[i]:.1f})",
            ha="center", va="bottom", fontsize=6.2, color="#111111", linespacing=1.08,
        )
    ax1.set_xticks(x)
    ax1.set_xticklabels(thresh_lbls, fontsize=7.8)
    ax1.set_xlim(-0.68, 6.68)
    ax1.set_ylim(0, 865)
    ax1.set_xlabel("Flood-depth threshold, $h$ > (m)", fontsize=8.2)
    ax1.set_ylabel("Inundated land area at 102 h (km²)", fontsize=8.2)
    ax1.set_title("(a) Flooded land area: BASE vs. CENTRAL", fontsize=8.8, fontweight="bold", pad=7)
    ax1.legend(loc="upper right", fontsize=7.2, frameon=True, fancybox=False, edgecolor="#333333", framealpha=1.0)
    ax1.tick_params(axis="y", labelsize=7.8)

    bar_cols = ["#9ECAE1" if i not in (1, 2) else ("#08519C" if i == 2 else "#2171B5") for i in range(len(x))]
    ax2.bar(x, -diff_km2, width=0.55, color=bar_cols, edgecolor="#0F2A43", lw=0.6, zorder=3)
    for i in range(len(x)):
        d_str = f"−{abs(diff_km2[i]):.2f}"
        p_str = f"(−{abs(diff_pct[i]):.2f}%)"
        ax2.text(
            x[i], -diff_km2[i] + 0.16,
            f"{d_str}\n{p_str}",
            ha="center", va="bottom", fontsize=5.9, linespacing=1.08,
            fontweight=("bold" if i in (1, 2) else "normal"),
            color=("#08306B" if i in (1, 2) else "#222222"),
        )
    ax2.set_xticks(x)
    ax2.set_xticklabels(thresh_lbls, fontsize=7.8)
    ax2.set_xlim(-0.75, 6.72)
    ax2.set_ylim(0, 7.2)
    ax2.yaxis.set_major_formatter(FuncFormatter(lambda v, _p: f"−{v:.1f}" if v > 0 else "0"))
    ax2.set_xlabel("Flood-depth threshold, $h$ > (m)", fontsize=8.2)
    ax2.set_ylabel("Area change, CENTRAL − BASE (km²)", fontsize=8.2)
    ax2.set_title("(b) Overbank inundation reduction", fontsize=8.8, fontweight="bold", pad=7)
    ax2.tick_params(axis="y", labelsize=7.8)

    save_jpeg_500(fig, SUB_DIR / "Figure 6.jpg")


# ==============================================================================
# FIGURE 10: FIELD VALIDATION (4-DISTRICT RTK & 20 FLOOD MARKS) (500 DPI JPEG)
# ==============================================================================
def build_fig9_field_validation():
    gt = json.loads((HAND_DIR / "ground_truth_metrics.json").read_text(encoding="utf-8"))
    comp = gt["comp_4dist"]
    marks = gt["marks_bc"]

    dist_en = {
        "Huyện Tây Hòa": "Tay Hoa",
        "TX. Đông Hòa": "Dong Hoa",
        "Huyện Phú Hòa": "Phu Hoa",
        "TP. Tuy Hòa": "Tuy Hoa City",
    }
    labels = [dist_en[d["district"]] for d in comp]
    v_rtk = [d["ldh_km2"] for d in comp]
    v_base = [d["base_all_03_km2"] for d in comp]
    v_cent = [d["cent_all_03_km2"] for d in comp]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4), gridspec_kw={"wspace": 0.25})

    # (a) 4-district RTK comparison
    x = np.arange(len(labels))
    w = 0.27
    ax1.bar(x - w, v_rtk, width=w, color="#2E75B6", edgecolor="#1B466E", lw=0.6, label=r"Le et al. (2022) published RTK 1:10,000 (peak, $h$ > 0 m)")
    ax1.bar(x, v_base, width=w, color="#C55A11", edgecolor="#7B3608", lw=0.6, label=r"BG_Flood BASE (102 h, $h$ > 0.3 m)")
    ax1.bar(x + w, v_cent, width=w, color="#2E7D32", edgecolor="#194D1C", lw=0.6, label=r"BG_Flood CENTRAL (102 h, $h$ > 0.3 m)")
    for i in range(len(labels)):
        ax1.text(x[i] - w - 0.01, v_rtk[i] + 1.8, f"{v_rtk[i]:.1f}", ha="center", va="bottom", fontsize=7.2, color="#1B466E", fontweight="bold")
        ax1.text(x[i] - 0.015, v_base[i] + 1.8, f"{v_base[i]:.1f}", ha="center", va="bottom", fontsize=7.1, color="#7B3608")
        ax1.text(x[i] + w + 0.025, v_cent[i] + 1.8, f"{v_cent[i]:.1f}", ha="center", va="bottom", fontsize=7.1, color="#194D1C")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=9.0)
    ax1.set_ylim(0, 148)
    ax1.set_ylabel("Inundated area (km²)", fontsize=9.5)
    ax1.set_title("(a) District flood extent vs. published RTK map", fontsize=10.0, fontweight="bold", pad=8)
    ax1.legend(loc="upper right", fontsize=7.6, frameon=True, fancybox=False, edgecolor="#333333", framealpha=1.0)
    ax1.tick_params(axis="y", labelsize=8.8)

    # (b) 20 surveyed flood marks scatter
    z_obs = np.array([m["z_obs"] for m in marks])
    zs_b = np.array([m["zs_base"] for m in marks])
    zs_c = np.array([m["zs_cent"] for m in marks])
    ids = np.array([m["id"] for m in marks])
    mask19 = ids != 20

    r_all_c = float(np.corrcoef(z_obs, zs_c)[0, 1])
    r_19_c = float(np.corrcoef(z_obs[mask19], zs_c[mask19])[0, 1])
    mae_all_c = float(np.mean(np.abs(zs_c - z_obs)))
    bias_19_c = float(np.mean(zs_c[mask19] - z_obs[mask19]))
    rmse_19_c = float(np.sqrt(np.mean((zs_c[mask19] - z_obs[mask19]) ** 2)))
    coef19 = np.polyfit(z_obs[mask19], zs_c[mask19], 1)
    x_line = np.linspace(3.5, 18.5, 50)

    ax2.plot([2, 20], [2, 20], color="#666666", lw=1.2, ls="--", label="1 : 1 reference line")
    ax2.plot(x_line, np.polyval(coef19, x_line), color="#1F4E79", lw=1.8, label=f"Linear fit (19 floodplain marks, $R$ = {r_19_c:.3f})")
    ax2.scatter(z_obs[mask19], zs_b[mask19], marker="^", s=38, facecolors="none", edgecolors="#C55A11", lw=1.1, label="BASE (102 h)", zorder=4)
    ax2.scatter(z_obs[mask19], zs_c[mask19], marker="o", s=30, color="#C00000", edgecolors="#590000", lw=0.6, label="CENTRAL (102 h)", zorder=5)
    ax2.scatter(z_obs[~mask19], zs_c[~mask19], marker="D", s=46, color="#FFC000", edgecolors="#8B0000", lw=1.1, label="Outlier Point 20 (coastal dune)", zorder=6)
    ax2.annotate("Point 20\n(0.01° rounding\non coastal dune)", xy=(z_obs[~mask19][0], zs_c[~mask19][0]),
                 xytext=(2.5, 13.0), fontsize=7.6, color="#8B0000", fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color="#8B0000", lw=1.1))
    bias_str = f"{bias_19_c:+.2f}".replace("-", "−")
    ax2.text(
        0.97, 0.04,
        f"All 20 marks (17 unique): $R$ = {r_all_c:.3f}, MAE = {mae_all_c:.2f} m\n"
        f"19 floodplain marks (16 unique): $R$ = {r_19_c:.3f}, RMSE = {rmse_19_c:.2f} m\n"
        f"19-mark mean bias (102 h vs. peak): {bias_str} m",
        transform=ax2.transAxes, ha="right", va="bottom", fontsize=7.3, color="#111111",
    )
    ax2.set_xlim(2, 20)
    ax2.set_ylim(2, 20)
    ax2.set_xlabel("Observed peak flood-mark elevation, Luong et al. (2024) (m)", fontsize=9.2)
    ax2.set_ylabel(r"Simulated water-surface elevation $\eta$ at 102 h (m)", fontsize=9.2)
    ax2.set_title("(b) Simulated stage vs. 20 published flood marks", fontsize=10.0, fontweight="bold", pad=8)
    ax2.legend(loc="upper left", fontsize=7.4, frameon=True, fancybox=False, edgecolor="#333333", framealpha=1.0)
    ax2.tick_params(labelsize=8.8)

    save_jpeg_500(fig, SUB_DIR / "Figure 10.jpg")


def main():
    SUB_DIR.mkdir(parents=True, exist_ok=True)
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    build_fig3_method_and_benchmark()
    build_fig4_domain_and_forcing()
    build_fig5_bathymetry_impact()
    build_fig6_7thresh_diff()
    build_fig6_propagation_and_ts()
    build_fig9_field_validation()
    print("[ALL MATPLOTLIB CHARTS & COMPOSITES COMPLETED AT 500 DPI]")


if __name__ == "__main__":
    main()
