# Vietnam Journal of Earth Sciences (VJES) Manuscript Package

> **Title:** *Two-Dimensional Hydrodynamic Flood Depth Mapping with Constrained River Bathymetry Correction of Satellite Elevation Data: Case Study of the November 2021 Flood in Phu Yen, Central Vietnam*  
> **Authors:** Ta-Phong Vo¹, Minh-Cuong Ha¹\*, Tich-Phuc Hoang¹  
> **Affiliation:** ¹ School of Aerospace Engineering, VNU University of Engineering and Technology, 144 Xuan Thuy, Cau Giay, Hanoi, Vietnam  
> **Corresponding author:** Minh-Cuong Ha (`cuonghm@vnu.edu.vn`)  
> **Updated:** December 23, 2026 (`52 pages` · `11 figures @ 500 dpi` · `9 tables` · `10 native OMML equations` · `25 Harvard references`)

---

## Manuscript Deliverables (`manuscript/`)

| File | Description |
| :--- | :--- |
| [`manuscript/text-Vo_et_al_2026_VJES.docx`](manuscript/text-Vo_et_al_2026_VJES.docx) | Editable VJES submission manuscript (double-spaced Times New Roman 12 pt, 10 native Word OMML equations, 9 three-line tables on separate pages, 11 figure captions, 25 Harvard references). |
| [`manuscript/text-Vo_et_al_2026_VJES_preview.pdf`](manuscript/text-Vo_et_al_2026_VJES_preview.pdf) | 52-page rendered PDF preview of the finalized manuscript. |
| [`manuscript/Cover_Letter_and_Submission_Checklist.docx`](manuscript/Cover_Letter_and_Submission_Checklist.docx) | Companion cover letter, declarations, and 5-referee template for journal submission (complete the referee table before uploading). |

---

## Publication Figures (`figures/` — 500 dpi, RGB, Arial)

All 11 figures are formatted to print dimensions (`≤ 18.0 × 21.5 cm`) at `500 dpi` in RGB color space. Note: `Figure 9.jpg` is losslessly resized-free JPEG-reencoded (`quality=95, optimize=True, progressive=True`, keeping exact `3543 × 3700` RGB @ `500 dpi`) so every tracked asset obeys the repository `5 MB` file-size cap (`3.12 MB`).

| Fig. | File | Summary | Size |
| :---: | :--- | :--- | :---: |
| **1** | [`figures/Figure%201.jpg`](figures/Figure%201.jpg) | Location and topographic setting of Phu Yen in South-Central Vietnam with Vietnam location inset. | 2.09 MB |
| **2** | [`figures/Figure%202.jpg`](figures/Figure%202.jpg) | Harmonized 30 m GIS inputs over the five-district lower plain: DEM, slope, HAND, and base Manning *n*. | 3.34 MB |
| **3** | [`figures/Figure%203.jpg`](figures/Figure%203.jpg) | Constrained raised-cosine river bathymetry correction method and synthetic benchmark verification. | 1.41 MB |
| **4** | [`figures/Figure%204.jpg`](figures/Figure%204.jpg) | `BG_Flood` 63 × 63 km domain, boundary types, 4 river inflow boxes, and Nov 26–30, 2021 forcings. | 2.79 MB |
| **5** | [`figures/Figure%205.jpg`](figures/Figure%205.jpg) | Spatial bed lowering (`CENTRAL` vs. `BASE`) and hydraulic impact (`Δh`, `Δη`) at *t* = 102 h. | 2.10 MB |
| **6** | [`figures/Figure%206.jpg`](figures/Figure%206.jpg) | Domain-wide flooded land area (`WF ≤ 0.5`) across seven depth thresholds (`BASE` vs. `CENTRAL`). | 0.68 MB |
| **7** | [`figures/Figure%207.jpg`](figures/Figure%207.jpg) | Spatiotemporal flood wave propagation (`CENTRAL`, 15–102 h) and 35-frame inundation area curves. | 2.29 MB |
| **8** | [`figures/Figure%208.jpg`](figures/Figure%208.jpg) | Hydrodynamic flow structure (`|U|`, *q*) and six-class flood depth map across the Tuy Hoa plain (*t* = 102 h). | 2.24 MB |
| **9** | [`figures/Figure%209.jpg`](figures/Figure%209.jpg) | Track 1 Sentinel-1A SAR spatial validation (05:36 ICT Nov 30, 2021) before and after 30 m HAND ≤ 15 m filtering. | 3.12 MB |
| **10** | [`figures/Figure%2010.jpg`](figures/Figure%2010.jpg) | Track 2 validation against published GPS/RTK flood map and 20 surveyed flood marks (*t* = 102 h). | 0.78 MB |
| **11** | [`figures/Figure%2011.jpg`](figures/Figure%2011.jpg) | Applied flood exposure and composite hazard assessment across the Tuy Hoa alluvial plain (*t* = 102 h). | 1.51 MB |

### Quick Visual Preview

| Study Area (Fig. 1) | Bathymetry Lowering & Impact (Fig. 5) |
| :---: | :---: |
| ![Figure 1](figures/Figure%201.jpg) | ![Figure 5](figures/Figure%205.jpg) |
| **Flow Structure & Depth Map (Fig. 8)** | **Sentinel-1A SAR + HAND Validation (Fig. 9)** |
| ![Figure 8](figures/Figure%208.jpg) | ![Figure 9](figures/Figure%209.jpg) |

---

## Reproducible Build Scripts (`scripts/`)

| File | Role |
| :--- | :--- |
| [`scripts/vjes_manuscript_content.py`](scripts/vjes_manuscript_content.py) | Full English manuscript prose, 9 table specifications, 11 figure captions, and 25 Harvard references. |
| [`scripts/vjes_omml_equations.xml`](scripts/vjes_omml_equations.xml) | Standalone archive of the 10 verified native Word OMML equations (`Eqs. 1–10`). |
| [`scripts/build_vjes_manuscript.py`](scripts/build_vjes_manuscript.py) | Runs scientific/citation integrity assertions and builds `text-Vo_et_al_2026_VJES.docx` + `Cover_Letter_and_Submission_Checklist.docx` (optional `--zip`). |
| [`scripts/export_vjes_qgis_maps.py`](scripts/export_vjes_qgis_maps.py) | PyQGIS 3.44 LTR print-layout exporter for native 500 dpi vector/raster maps (Figures 1, 2, 4a, 5a/c–d, 7a–f, 8, 9, 11). |
| [`scripts/generate_vjes_charts_and_compose.py`](scripts/generate_vjes_charts_and_compose.py) | Matplotlib chart generator and multi-panel composer (Figures 3, 4, 5, 6, 7, 10). |

### Rebuild the Manuscript DOCX (No GIS Rasters Required)

```powershell
python -X utf8 paper_vjes/scripts/build_vjes_manuscript.py --output-dir paper_vjes/output
```

Optional flags: `--figures-dir <path>`, `--omml-xml <path>`, `--zip` (also packages DOCX + `Figure 1..11.jpg` into `paper_vjes/output/vjes_manuscript_bundle.zip`).

### Regenerate Figures from External GIS & Simulation Outputs

Set the following environment variables before running the map/chart scripts:
- `export_vjes_qgis_maps.py` (run inside QGIS 3.44 Python environment): `VJES_OUT_ROOT`, `VJES_FIGURES_DIR`, `VJES_DATA_HAND`, `VJES_DATA_HUONGA`, `QGIS_NORTH_ARROW`.
- `generate_vjes_charts_and_compose.py`: `VJES_OUT_ROOT`, `VJES_FIGURES_DIR`, `PHUYEN_GIS_DIR`, `PHUYEN_SIM_DIR`, `PHUYEN_HAND_DIR`.
