# -*- coding: utf-8 -*-
"""
Complete scientific content (consistent American English) for the Vietnam Journal of
Earth Sciences (VJES) research article transformed from the finalized graduation thesis
of Vo Ta Phong (2026).

All quantitative values are taken strictly from verified thesis ground-truth artifacts:
  - ground_truth_metrics.json
  - audit_forcing_and_sources.json
  - build_manifest_phuc.json / chap1_phuc.py / chap2_phuc.py / chap3_phuc.py
  - finalise_20261111/comparison/timeseries.csv
"""
from __future__ import annotations

TITLE = (
    "TWO-DIMENSIONAL HYDRODYNAMIC FLOOD DEPTH MAPPING WITH CONSTRAINED RIVER "
    "BATHYMETRY CORRECTION OF SATELLITE ELEVATION DATA: CASE STUDY OF THE "
    "NOVEMBER 2021 FLOOD IN PHU YEN, CENTRAL VIETNAM"
)

AUTHORS = [
    ("Ta-Phong Vo", "1"),
    ("Minh-Cuong Ha", "1,*"),
    ("Tich-Phuc Hoang", "1"),
]

AFFILIATIONS = [
    ("1", "School of Aerospace Engineering, VNU University of Engineering and Technology, 144 Xuan Thuy, Cau Giay, Hanoi, Vietnam"),
]

CORRESPONDING_LINE = "*Corresponding author: Minh-Cuong Ha, E-mail: cuonghm@vnu.edu.vn__VJES_FN_ABBREV__"

ABBREV_FOOTNOTE = (
    "Non-standard abbreviations: BASE, Baseline Unmodified-DEM Scenario; CENTRAL, Central "
    "Bathymetry-Corrected Scenario; CFL, Courant–Friedrichs–Lewy; CL, Continuous Loss; "
    "CSI, Critical Success Index; DEM, Digital Elevation Model; DSM, Digital Surface Model; "
    "ECMWF, European Centre for Medium-Range Weather Forecasts; EGM2008, Earth Gravitational "
    "Model 2008; EPSG, European Petroleum Survey Group; GDAL, Geospatial Data Abstraction "
    "Library; GeoAI, Geospatial Artificial Intelligence; GPU, Graphics Processing Unit; GRD, "
    "Ground Range Detected; HAND, Height Above the Nearest Drainage; ICT, Indochina Time "
    "(UTC+7); IL, Initial Loss; IoU, Intersection over Union; IW, Interferometric Wide swath; "
    "JRC, Joint Research Centre; MAE, Mean Absolute Error; OGC, Open Geospatial Consortium; "
    "RMSE, Root Mean Square Error; RTC, Radiometric Terrain Correction; RTK, Real-Time "
    "Kinematic; SAR, Synthetic Aperture Radar; SWE, Shallow Water Equations; VRAM, Video "
    "Random-Access Memory; WF, Permanent Water Fraction."
)

ABSTRACT = (
    "Coastal alluvial plains in South-Central Vietnam face severe, rapid flooding from monsoon "
    "rainfall and upstream reservoir releases. Satellite Synthetic Aperture Radar (SAR) maps "
    "all-weather flood extents but cannot quantify continuous flood depth, flow velocity, or "
    "composite hydraulic hazard. Two-dimensional Shallow Water Equations (SWE) modeling fills "
    "this gap, yet global Digital Elevation Models (DEMs) record only the river water surface "
    "and omit submerged bathymetry, while unconstrained channel carving can breach diversion "
    "weirs and coastal solver masks. This study couples a geometry- and structure-constrained "
    "raised-cosine bathymetry correction on Copernicus DEM GLO-30 with the Graphics Processing "
    "Unit (GPU)-accelerated BG_Flood solver at 30\u00a0m resolution for the November 26–30, 2021 "
    "flood in Phu Yen Province, packaged into an Open Geospatial Consortium (OGC) GeoPackage. "
    "Forty-one natural river reaches (*W* ≥ 60\u00a0m; 102.82\u00a0km) and 66 bottleneck cells are "
    "excavated (CENTRAL; 10.20 × 10^6\u00a0m^3) under a −3.50\u00a0m safety floor and a rigid "
    "187-cell lock preserving Dong Cam weir, paired against the unmodified DEM (BASE). On an "
    "8,192-cell synthetic channel, equal-volume cosine carving reduces depth Root Mean Square "
    "Error (RMSE) by 54.33% versus flat-bottom carving (0.0801 vs. 0.1753\u00a0m), while weir "
    "locking cuts RMSE by 60.28% (Intersection over Union [IoU] 0.5042 to 0.8469). In Phu Yen "
    "at 102\u00a0h, CENTRAL raises in-channel unit discharge by 9.07%, lowers in-channel stage "
    "by 0.106\u00a0m, and reduces overbank inundation (*h* > 0.3\u00a0m) by 4.99\u00a0km^2 "
    "(537.44 to 532.45\u00a0km^2), while composite *h*–*q* zoning identifies 353.07\u00a0km^2 "
    "(66.31%) as High–Very High hazard exposing 1,232.1\u00a0ha of built-up area and "
    "22,454.4\u00a0ha of cropland. Two-track validation yields raw Sentinel-1A SAR Critical "
    "Success Index (CSI) values of 38.55% (BASE) and 38.27% (CENTRAL), rising to 42.93% and "
    "42.63% full-swath (47.79% and 47.48% inside the flood-prone HAND ≤ 15\u00a0m zone, with "
    "comparable Precision of 62.85% and 62.91%) after removing 105.54\u00a0km^2 of hillslope "
    "shadows, alongside consistent four-district ranking against published Real-Time Kinematic "
    "(RTK) statistics (275.58 and 270.93 vs. 310.22\u00a0km^2) and *R* = 0.86 across 20 flood-mark "
    "records (17 unique coordinates; *R* = 0.98 across 19 floodplain records / 16 unique "
    "coordinates)."
)

KEYWORDS = (
    "Flood depth mapping; BG_Flood; river bathymetry correction; Copernicus DEM; "
    "Sentinel-1 SAR; Phu Yen."
)

# Inline markup helper syntax supported by build_vjes_manuscript.py:
#   *text*    -> italic (e.g., mathematical variables *h*, *q*, *n*, *R*)
#   ^text^    -> superscript (e.g., m^2/s, 10^6, s/m^1/3)
#   ~text~    -> subscript (e.g., *z*~min~, *S*~fx~, *R*~h~)
# Equations inserted via ("EQ", eq_num) where eq_num is 1..10.

SECTIONS = [
    ("1. Introduction", [
        (None, [
            "Coastal alluvial plains along South-Central Vietnam are among the most flood-prone "
            "environments in Southeast Asia. Steep eastward slopes descending from the Truong Son "
            "Range feed short, high-gradient river networks into narrow coastal deltas constrained "
            "seaward by sand dunes, transportation embankments, and constricted estuaries. When "
            "prolonged monsoon rainfall coincides with emergency releases from upstream hydropower "
            "reservoirs, floodwaters concentrate rapidly and produce deep, prolonged inundation "
            "across agricultural lands and urban settlements (Le et al., 2022; Luong et al., 2024). "
            "Accurate, spatially continuous mapping of flood depth, flow velocity, and unit "
            "discharge is therefore essential for hazard zoning, emergency response, and "
            "floodplain planning.",

            "Flood mapping workflows generally follow two complementary paradigms: active "
            "microwave remote sensing and physics-based hydrodynamic modeling. C-band Synthetic "
            "Aperture Radar (SAR) imagery from the Copernicus Sentinel-1 constellation penetrates "
            "dense storm cloud cover day and night, enabling automated surface-water delineation "
            "through radiometric terrain correction (RTC), Otsu thresholding, and terrain-based "
            "mountain-shadow filtering using Height Above the Nearest Drainage (HAND) "
            "(Donchyts et al., 2016; ESA, 2024; Nguyen, 2018; Vo et al., 2018). Nevertheless, "
            "polar-orbiting SAR acquisitions occur at 6- to 12-day revisit intervals, capturing "
            "only instantaneous static flood extents while omitting direct observations of water "
            "depth or flow velocity. Furthermore, double-bounce radar scattering from building "
            "walls and emergent tree canopies routinely causes SAR classifiers to misidentify "
            "inundated villages and vegetated floodplains as dry land (EO4GEO, 2021; Hawker et al., "
            "2024; Le et al., 2022). Conversely, GIS-based empirical interpolation of historical "
            "flood marks provides valuable post-event envelopes (Luu et al., 2021) but cannot "
            "resolve transient flood-wave propagation or hydrodynamic momentum.",

            "Two-dimensional (2D) hydrodynamic models solving the Saint-Venant Shallow Water "
            "Equations (SWE) overcome these limitations by simulating coupled mass and momentum "
            "conservation across river channels and floodplains simultaneously (Delestre et al., "
            "2013; Luong et al., 2024; Nguyen et al., 2023). While CPU-based solvers often incur "
            "prohibitive runtimes over multi-million-cell domains, block-uniform quadtree solvers "
            "executed on Graphics Processing Units (GPUs), such as the open-source BG_Flood model "
            "(Bosserelle et al., 2021), enable 30 m basin-scale simulations on a single workstation "
            "GPU. Yet the predictive fidelity of 2D hydrodynamic modeling in data-scarce basins "
            "remains fundamentally constrained by terrain representation. Even next-generation "
            "open global elevation products such as Copernicus DEM GLO-30 are Digital Surface "
            "Models (DSMs) derived from radar interferometry that reflect from the water surface "
            "rather than penetrating the water column (Copernicus Programme, 2022; Hawker et al., "
            "2024). As demonstrated by Nguyen et al. (2026), omitting submerged channel bathymetry "
            "reduces cross-sectional conveyance capacity and induces premature overbank spilling. "
            "However, naive flat-bottom or unconstrained channel burning introduces unphysical "
            "vertical bank discontinuities, can inadvertently excavate hydraulic control structures "
            "such as diversion weirs, and can depress estuarine bed elevations below numerical "
            "solver masking thresholds.",

            "To address this gap, the present study tests the hypothesis that integrating a "
            "geometry- and structure-constrained raised-cosine river bathymetry correction on "
            "Copernicus DEM GLO-30 into a GPU-accelerated 2D SWE framework (BG_Flood) measurably "
            "enhances in-channel flood conveyance, lowers channel water surface elevations, and "
            "reduces spurious overbank floodplain inundation without destabilizing coastal "
            "boundaries or hydraulic structures. Using the severe November 26–30, 2021 flood in "
            "Phu Yen Province, Central Vietnam, as a controlled experimental testbed, this work "
            "pursues three specific objectives: (1) harmonize an open-access 30 m geospatial "
            "modeling dataset covering topography, land-cover roughness, infiltration, and "
            "hydrometeorological forcings; (2) formulate and benchmark a raised-cosine bathymetric "
            "carving protocol incorporating a coastal bed-elevation safety floor and a rigid weir "
            "protection lock; and (3) quantify the hydrodynamic response and validate both the "
            "unmodified terrain (BASE) and bathymetry-corrected terrain (CENTRAL) against "
            "Sentinel-1A SAR imagery, a 109-point Real-Time Kinematic (RTK) flood survey, and 20 "
            "field-measured flood marks. Both synthetic benchmark testing and full-basin paired "
            "simulations confirm that the proposed objectives were achieved with physically "
            "consistent conveyance gains and coherent multi-source observational agreement.",
        ]),
    ]),

    ("2. Study area and November 2021 flood event", [
        (None, [
            "The study area encompasses the Lower Ba River Basin, the Tuy Hoa alluvial plain, "
            "the Banh Lai–Ban Thach River system, and the lower Ky Lo River–O Loan Lagoon coastal "
            "corridor in Phu Yen Province, South-Central Vietnam (Fig. 1). Topography transitions "
            "sharply from steep, forested Truong Son uplands in the west (Son Hoa, Song Hinh, and "
            "Dong Xuan districts, rising from 25 m to 1,449 m under the EGM2008 vertical datum) to "
            "the low-gradient Tuy Hoa coastal delta in the east (Phu Hoa, Tay Hoa, Dong Hoa, and "
            "Tuy Hoa City, predominantly 1–15 m elevation). Along the eastern margin, coastal sand "
            "dunes, National Highway 1A, and the North–South railway embankment impede sheet drainage "
            "to the East Sea, channeling flood outflow through narrow coastal inlets including the "
            "Da Dien, Da Nong, Tien Chau, and O Loan estuaries (Le et al., 2022; Luong et al., "
            "2024; Nguyen et al., 2021).",

            "Although the entire Ba River Basin spans approximately 13,900 km^2 extending into "
            "the Central Highlands, flood inflows entering the lower Phu Yen plain are directly "
            "regulated by the two terminal cascade reservoirs mandated under Prime Minister's "
            "Decision No. 878/QD-TTg (Prime Minister of Vietnam, 2018): the Song Ba Ha Hydropower "
            "Reservoir on the Ba River mainstem (dead storage level 101.00 m, normal pool level "
            "105.00 m, total storage capacity 349.70 × 10^6 m^3) and the Song Hinh Hydropower "
            "Reservoir on the Hinh tributary (dead storage level 196.00 m, normal pool level "
            "209.00 m, total storage capacity 357.00 × 10^6 m^3). Downstream on the Ba River, the "
            "Dong Cam diversion weir controls water distribution into the North–South irrigation "
            "canal network at the apex of the Tuy Hoa Plain, while the Tam Giang weir and Ngan Son "
            "bifurcation govern northern flood routing along the Ky Lo River toward Tien Chau "
            "Estuary and O Loan Lagoon (Luong et al., 2024; Nguyen et al., 2021).",

            "Between November 26 and November 30, 2021, an extreme monsoon rain–flood event "
            "struck Phu Yen Province after five consecutive autumn flood pulses had already filled "
            "upstream reservoirs (NDPSC, 2022). Official provincial rain-gauge totals reached "
            "200–683 mm across Phu Yen, with 250–428 mm concentrated on November 30 alone at "
            "inland and coastal stations including Eabar (428 mm), Ealy (418 mm), Song Hinh "
            "(376 mm), Son Xuan (332 mm), Son Nguyen (314 mm), An Chan (296 mm), Son Hoa (288 mm), "
            "and An My (250 mm) (Phu Yen PPC, 2021). Emergency spillway releases from Song Ba Ha "
            "reached 9,400 m^3/s during the afternoon of November 30, driving peak stage at Phu "
            "Lam hydrological station to 4.63 m (0.93 m above Alarm Level 3, rising 3.2 m within "
            "18 h) (NDPSC, 2022). The flood inundated approximately 17,845 houses (17,800 below "
            "1 m and 45 exceeding 1 m), damaged more than 1,800 ha of rice and upland crops "
            "(469 ha of rice and 1,373 ha of other crops), and destroyed 18.68 km of irrigation "
            "canals (Le et al., 2022; Phu Yen PPC, 2021).",

            "To maintain strict spatial accounting throughout the analysis, three nested spatial "
            "extents are distinguished (Fig. 1): (1) the full 63 × 63 km hydrodynamic computational "
            "domain (3,969 km^2, including coastal marine waters and upland river inflow corridors); "
            "(2) the floodable land mask within the domain defined by permanent water fraction "
            "WF ≤ 0.5, which excludes perennial riverbeds, reservoirs, lagoons, and the East Sea; "
            "and (3) the valid Sentinel-1A SAR validation mask comprising 2,848,260 land cells "
            "(2,563.43 km^2) intersecting the November 30, 2021 satellite swath. Thematic maps of "
            "the lower plain highlight the five core coastal districts (Tuy An, Phu Hoa, Tuy Hoa "
            "City, Tay Hoa, and Dong Hoa) and magnified four-district views of the Tuy Hoa Plain.",
        ]),
    ]),

    ("3. Materials and methods", [
        ("3.1. Multi-source geospatial data integration, GeoDatabase, and parameterization", [
            "Open-access geospatial, meteorological, and validation datasets originate in "
            "heterogeneous coordinate systems, spatial resolutions (10 m to 0.25°), and data "
            "structures. To ensure exact geometric alignment across all model inputs and "
            "diagnostics, eight core datasets (Table 1) were projected to the WGS 84 / UTM Zone "
            "49N planar coordinate system (EPSG:32649) and harmonized onto a single Master Grid "
            "spanning Easting *X* = 270,000–333,000 m and Northing *Y* = 1,415,000–1,478,000 m "
            "(2,100 rows × 2,100 columns; Δ*x* = Δ*y* = 30 m; cell area 900 m^2) using QGIS 3.44 "
            "(QGIS Development Team, 2025) together with automated Python processing scripts built "
            "on GDAL and Rasterio. Resampling operators were matched to physical variable type: "
            "bilinear interpolation for continuous elevation (Copernicus DEM), nearest-neighbor "
            "resampling for binary Sentinel-1A SAR inundation masks, modal aggregation for discrete "
            "10 m ESA WorldCover 2021 land-cover classes, and binary fractional averaging for "
            "permanent water fraction WF. When converting GeoTIFF rasters anchored at upper-left "
            "pixel corners (*x*~UL~, *y*~UL~), grid coordinates (*x*~*c*~ = *x*~UL~ + (*c* + 0.5)Δ*x*, "
            "*y*~*r*~ = *y*~UL~ − (*r* + 0.5)Δ*y*) were aligned to BG_Flood's finite-volume cell "
            "centers (*x*~ll~ + Δ*x*/2, *y*~ll~ + Δ*y*/2), eliminating a potential half-cell "
            "diagonal shift (√(15^2 + 15^2) ≈ 21.21 m) across all 4,410,000 cells (0.0 m round-trip "
            "positional error) so river centerlines, weir locks, and inflow boxes align exactly.",

            "Copernicus DEM GLO-30 (Copernicus Programme, 2022; EGM2008 vertical datum) provided "
            "100% valid elevation coverage across all 4,410,000 cells (0 NoData pixels), ranging "
            "from −3.00 m in coastal channels to +1,449.03 m in the western mountains (with 760 "
            "negative-elevation estuarine/lagoon cells, all lying safely above the −4.00 m solver "
            "mask). Terrain slope *S* = (180°/π) arctan((*g*~*x*~^2 + *g*~*y*~^2)^1/2) (0–56.08°) "
            "was derived via second-order central finite differences (ranging from <2° across the "
            "Tuy Hoa delta to >25° on western uplands). A local 30 m HAND raster (0–614.27 m, "
            "excluding 874,556 permanent-water and marine NoData cells) was computed directly on "
            "the harmonized Copernicus DEM via D8 flow routing with a 500-cell (0.45 km^2) "
            "drainage initiation threshold following the methodology of Donchyts et al. (2016) "
            "(Fig. 2a–c). Low HAND values (0–3 m) cleanly delineate the alluvial floodways of the "
            "Ba, Ban Thach, and Ky Lo rivers relative to upland hillslopes (HAND > 15 m).",

            "Surface hydraulic resistance and infiltration losses were parameterized from the "
            "10 m ESA WorldCover 2021 v200 land-cover product (Zanaga et al., 2022) via two "
            "parallel 10 m-to-30 m resampling branches (each 30 m cell aggregates nine 10 m "
            "pixels). Modal resampling assigned dominant classes—forest (52.7%), permanent water "
            "(21.75%, 863.12 km^2), bare or sparse sand (0.64%, 25.30 km^2), cropland (14.3%), "
            "grassland (8.2%), and built-up settlements (2.3%) across the 3,969 km^2 domain—to "
            "Manning roughness *n* (0.0330–0.1500 s/m^1/3; Fig. 2d), Initial Loss (IL, 0–20 mm), "
            "and Continuous Loss (CL, 0–4.5 mm/h) following regional shallow-water guidelines "
            "(Delestre et al., 2013; Nguyen et al., 2023) (Table 2). To represent unresolved "
            "paddy bunds and minor rural embankments across the coastal plain, floodplain roughness "
            "within Easting 301.5–323.5 km was scaled by ×1.5 (capped at 0.1500 s/m^1/3); "
            "operational grid auditing notes that this spatial multiplier band also encompasses "
            "339,331 permanent-water cells (class 80, *n* = 0.0495 s/m^1/3, including 3,796 of "
            "17,373 excavated channel cells), applied identically in BASE and CENTRAL. Likewise, "
            "while GIS tables specify class-based IL and CL, GPU runtime parameters imposed a "
            "uniform 20 mm initial loss and small continuous loss (10^−6 to 10^−5 m/s, subject to "
            "wet-depth gating *h* ≥ 0.05 m), yielding cumulative modeled infiltration of "
            "66,036.7 m^3 (0.0048% of the 1,368.15 × 10^6 m^3 rainfall volume over 0–105.0 h, "
            "and 1,370.75 × 10^6 m^3 to GPU stop at 105.19 h)—physically consistent with "
            "saturated soils following five preceding flood pulses (NDPSC, 2022) and invariant "
            "between BASE and CENTRAL. Binary fractional averaging separately produced a continuous "
            "permanent water fraction WF ∈ [0, 1] separating perennial water (WF > 0.5) from "
            "floodable land (WF ≤ 0.5).",

            "Hourly regional rainfall for November 26–30, 2021 was extracted and spatially averaged "
            "across a 4 × 4 (16-node) regional European Centre for Medium-Range Weather Forecasts "
            "(ECMWF) ERA5 grid spanning 12.30°–13.60°N and 108.40°–109.80°E (0.25° resolution; "
            "Hersbach et al., 2020). Because coarse ~31 km reanalysis grids systematically "
            "underestimate convective extreme precipitation and require amplitude bias adjustment for "
            "hydrological impact modeling (Cucchi et al., 2020), the hourly series was scaled by a "
            "uniform factor of 2.0 and benchmarked against the provincial rain-gauge network "
            "(200–683 mm province-wide; 250–428 mm at inland/coastal gauges; Phu Yen PPC, 2021). "
            "This forcing delivers 344.71 mm cumulative rainfall over the 0–105.0 h analysis window "
            "(1,368.15 × 10^6 m^3 across the 3,969 km^2 domain; peak intensity 8.51 mm/h at 79 h; "
            "394.67 mm over the full 120 h archive horizon), converted once to SI units (m/s).",

            "To guarantee portability and reproducible spatial analytics, all 27 harmonized spatial "
            "layers (19 aligned 30 m GeoTIFF rasters and 8 vector layers with R-tree spatial "
            "indexes, zero geometry errors, and ISO 19115 XML metadata) and 4 integer-primary-key "
            "attribute tables (203 records covering land-cover lookup, 106 hourly boundary rows, "
            "70 paired BASE/CENTRAL time-series records, and a 19-raster QC catalog) were packaged "
            "into a standardized OGC GeoPackage (PhuYen_Flood_BGFlood_2021.gpkg, 388.0 KB; total "
            "103.13 MB including GeoTIFFs) linked via relative paths in QGIS 3.44 "
            "(PhuYen_Flood_BGFlood_2021.qgz; 31/31 layers, 3 foreign-key relations, and 4 "
            "registered SQL Views verified on relocation), enabling direct ST_Within and "
            "ST_Intersects attribute and reach diagnostics.",
        ]),

        ("3.2. Constrained river bathymetry correction on Copernicus DEM", [
            "Because Copernicus DEM GLO-30 reflects off the free water surface, submerged river "
            "channels are absent from the raw terrain, while small bridges and road culverts can "
            "form artificial 30 m grid blockages. Representing a smooth transverse channel trough "
            "without staircase aliasing on a 30 m raster requires a minimum channel width of two "
            "grid cells (*W* ≥ 60 m). Intersecting the HydroRIVERS reach network (Linke et al., "
            "2019) with classified persistent river waterbody polygons derived from multi-decadal "
            "Joint Research Centre (JRC) Global Surface Water occurrence data (≥20% occurrence "
            "threshold, 1984–2020, reconciled against the 1984–2024 release; Pekel et al., 2016)—"
            "measuring perpendicular river widths *W* directly across those "
            "polygons while explicitly excluding the wide, shallow brackish O Loan Lagoon and two "
            "narrow artificial irrigation canals of the Dong Cam system (55.21 km total length, "
            "width <30 m)—defined the primary bathymetric target scope (Scope B1): exactly 41 "
            "natural river reaches totaling 102.823 km (32 reaches in the Ba River system, 6 in "
            "the Ban Thach system, and 3 in the Ky Lo–Ngan Son system; GeoPackage spatial overlays "
            "show 40 reaches spanning 101.28 km across seven Phu Yen districts plus 0.24 km at "
            "open estuaries, while one upper Ba reach [ID 41352752, 1.30 km] extends upstream "
            "into M'Drak District, Dak Lak). Narrower upper tributaries "
            "(Scopes B2 and B3, comprising 82 and 89 reaches, respectively) were retained "
            "unmodified on the 30 m grid to prevent over-excavation. Separately, 66 isolated "
            "single- to four-cell bridge/culvert obstructions (47 clusters; maximum lowering "
            "0.996 m) were identified for local bottleneck clearing.",

            "Centerline sub-surface channel depth *d* (m) for each of the 41 B1 reaches was "
            "estimated from downstream hydraulic geometry (Delestre et al., 2013; Nguyen et al., "
            "2026). For the single steep upstream reach displaying a clearly positive DEM "
            "water-surface slope (*S* > 0; 2.44% of reaches), depth *d* was solved from Manning's "
            "uniform-flow equation for an equivalent rectangular cross-section with *n* = "
            "0.035 s/m^1/3:",

            ("EQ", 1),

            "where *Q* is representative discharge (m^3/s), *A* = *Wd* is wetted cross-sectional "
            "area (m^2), *W* is measured water-surface width (m), and *R*~h~ is hydraulic radius "
            "(m). For the remaining 37 tidally influenced lower reaches (90.24%) and 3 reaches "
            "exhibiting flat or mildly noisy DEM water-surface slopes (*S* ≤ 0; 7.32%), centerline "
            "depth *d* was parameterized using a conservative lower-bound variant of the open-source "
            "HydroMT power-law formulation (Deltares, 2024): whereas default HydroMT applies "
            "bankfull discharge *Q*~bf~ with a 1.0 m minimum depth floor (min_rivdph = 1.0 m), this "
            "study substitutes long-term mean annual discharge *Q*~mean~ (DIS_AV_CMS) extracted from "
            "HydroRIVERS (Linke et al., 2019) and omits the 1.0 m floor so smaller tributary "
            "branches are not over-excavated:",

            ("EQ", 2),

            "with standard coefficients *c* = 0.27 and *f* = 0.30 yielding physically conservative "
            "excavation depths suitable when surveyed bathymetric cross-sections are unavailable.",

            "To avoid abrupt vertical sidewalls produced by uniform rectangular channel burning, "
            "excavation within a half-width corridor *W*/2 around each B1 centerline was clipped "
            "strictly to the associated multi-decadal JRC persistent river waterbody polygons "
            "(Pekel et al., 2016)—yielding 18,320 unique B1 cells (11,377 along the Ba River, "
            "6,171 along Ban Thach, and 772 along Ky Lo), including 5,178 seasonal sandbar and "
            "braided channel-margin cells coded WF ≤ 0.5 by single-year ESA WorldCover 2021 "
            "(3,937 among the 17,373 cells lowered by >1 cm) while leaving dry floodplains and "
            "settlements unaltered—and distributed using a raised-cosine transverse weighting "
            "function of perpendicular distance *s* (0 ≤ *s* ≤ *W*/2) from the centerline "
            "(Fig. 3a):",

            ("EQ", 3),

            "Equation (3) enforces maximum lowering δ*z* = *d* along the thalweg (*s* = 0) and "
            "smoothly tapers to zero at the water's edge (*s* = *W*/2), merging seamlessly into "
            "natural riverbanks (Fig. 3c). At river confluences, reach overlaps, and merges with "
            "the 66 bottleneck-clearing cells, the element-wise maximum operator (max) was applied "
            "instead of summation to prevent artificial scour pits.",

            "Before updating terrain elevations, every modified cell was required to satisfy "
            "three strict physical and numerical safety constraints: (1) excavation-only "
            "monotonicity (effective lowering δ*z*~eff~ ≥ 0 everywhere, prohibiting artificial "
            "bed aggradation); (2) a coastal bed-elevation safety floor clamped at "
            "*z*~floor~ = −3.50 m via *z*~new~ = min(*z*~raw~, max(*z*~raw~ − δ*z*, −3.50 m)) so "
            "cells already below −3.50 m are never artificially raised while all modified cells "
            "retain at least a 0.50 m safety margin above BG_Flood's deactivation threshold "
            "(minmask = −4.00 m; Fig. 3b); and (3) a rigid hydraulic-"
            "structure lock (δ*z* = 0) across the 187-cell window (rows 1272–1288, columns "
            "1212–1222) spanning the Dong Cam diversion weir so its crest elevation remains 100% "
            "intact. Geometric sensitivity across the 41 B1 reaches was evaluated using "
            "method-dependent depth uncertainty bounds—LOW (×0.35 for the 37 tidal reaches, "
            "×0.40 for the 3 non-tidal power-law reaches, and ×0.50 for the single Manning "
            "reach), CENTRAL (×1.00), and HIGH (×2.00, ×1.80, and ×1.70, respectively; Table 3)—"
            "confirming zero violations of the −3.50 m safety floor across all three variants. "
            "Merging the B1 CENTRAL bathymetry (10,170,012.30 m^3) with the 66 bottleneck-"
            "clearing cells yielded the final CENTRAL terrain: 18,385 modified cells (16.55 km^2) "
            "and 10,201,295.70 m^3 total excavated volume.",

            "Prior to basin-scale deployment, the choice of raised-cosine profile (Eq. 3) and "
            "weir protection lock was independently tested on a 64 × 128 cell (8,192-cell, "
            "Δ*x* = 30 m) synthetic benchmark domain containing a 992-cell channel corridor driven "
            "by a triangular flood hydrograph peaking at *Q* = 200 m^3/s over 3,600 s against a "
            "prescribed reference bathymetry run with the identical BG_Flood SWE solver to isolate "
            "geometric carving error from numerical discretization. Equal-volume flat-bottom and "
            "raised-cosine excavations (901,295.03 m^3) were compared alongside a uniform 2.0 m "
            "flat-box excavation (1,785,600.00 m^3), followed by a transverse structure test "
            "embedding a 24-cell weir with protection toggled off versus on.",
        ]),

        ("3.3. GPU-accelerated two-dimensional hydrodynamic model setup", [
            "Flood wave propagation was simulated with the open-source GPU hydrodynamic model "
            "BG_Flood (Bosserelle et al., 2021), implemented in Python/CuPy to solve the "
            "conservative 2D depth-averaged Shallow Water Equations (Delestre et al., 2013). At "
            "each grid cell (*x*, *y*) and time *t*, water depth *h* ≥ 0 (m), water surface "
            "elevation η (m), and bed elevation *z* (m) satisfy the geometric identity and "
            "perturbation relation:",

            ("EQ", 4),

            "Mass conservation with direct rainfall intensity *R* (m/s), infiltration rate *I* "
            "(m/s), and vertical river inflow source *S*~r~ (m/s)—together with *x*- and "
            "*y*-momentum conservation driven by hydrostatic pressure, bed-slope gravity "
            "(*g* = 9.81 m/s^2), and spatially distributed Manning bed friction (*S*~fx~, "
            "*S*~fy~)—are governed by:",

            ("EQ", 5),
            ("EQ", 6),
            ("EQ", 7),

            "where *S*~r~ = *Q*(*t*)/*A*~box~ inside the four river inflow source boxes and "
            "*S*~r~ = 0 elsewhere, *u* and *v* are depth-averaged velocity components (m/s), flow "
            "speed is |*U*| = (*u*^2 + *v*^2)^1/2 (m/s), unit discharge is *q* = *h*·|*U*| "
            "(m^2/s), and bed friction slopes are computed semi-implicitly as "
            "*S*~fx~ = *n*^2*u*(*u*^2 + *v*^2)^1/2/*h*^4/3 and "
            "*S*~fy~ = *n*^2*v*(*u*^2 + *v*^2)^1/2/*h*^4/3. BG_Flood discretizes Eqs. (5)–(7) "
            "via a second-order well-balanced Kurganov–Petrova finite-volume scheme with "
            "Predictor–Corrector time stepping, Minmod slope limiting (θ = 1.3), dry–wet "
            "threshold ε = 10^−4 m, and velocity wet threshold *h* > 0.001 m, adapting the time "
            "step Δ*t* dynamically under the Courant–Friedrichs–Lewy (CFL) stability condition "
            "(*C* = 0.5):",

            ("EQ", 8),

            "Domain bounds (63 × 63 km) were chosen jointly from hydrological control geometry "
            "and single-GPU memory limits. Positioning the western boundary at *X* = 270,000 m "
            "immediately upstream of the Song Ba Ha and Song Hinh terminal hydropower dams "
            "eliminates the need to simulate upper Central Highlands reservoir cascades while "
            "encompassing the full lower Ba, Ban Thach, and Ky Lo–O Loan plains eastward to the "
            "East Sea (Luong et al., 2024; Nguyen et al., 2021; Prime Minister of Vietnam, 2018). "
            "Computationally, running BG_Flood at a single uniform quadtree refinement level "
            "(initlevel = minlevel = maxlevel = 0) partitions the 2,100 × 2,100 grid (4,410,000 "
            "valid cells) into 132 × 132 = 17,424 active 16 × 16 GPU blocks—stored as 18 × 18 "
            "arrays with a 1-cell halo for inter-block flux exchange—consuming ~14.89 GB of peak "
            "video random-access memory (VRAM) on a single 16 GB NVIDIA RTX A4000 GPU without "
            "coarsening spatial resolution (Table 4). Isolated runtime verification tests prior to "
            "production confirmed zero-flux closed-basin wall conservation (0.0 m drift) and 20/20 "
            "CUDA–CPU operator parity (closed-volume drift ≤ 5.04 × 10^−16).",

            "Simulations started at *t* = 0 (00:00 Indochina Time [ICT, UTC+7] on November 26, "
            "2021) from rest (*u* = *v* = 0) with a uniform coastal initial water surface "
            "*z*~s,init~ = 1.0 m approximating elevated late-November monsoon nearshore water levels "
            "after five consecutive autumn flood pulses, leaving all land cells with *z* ≥ 1.0 m "
            "initially dry (*h* = 0). Following the Python/CuPy BG_Flood runtime boundary "
            "convention (swapping open-outflow versus Dirichlet labels relative to the C++ manual; "
            "Bosserelle et al., 2021), the western mountain boundary was set as a closed reflective wall (Type 0) to "
            "prevent back-leakage near the Song Ba Ha inflow box, whereas the eastern (East Sea), "
            "northern, and southern boundaries were set as open zero-gradient outflow boundaries "
            "(Type 2) to allow unimpeded flood drainage (Fig. 4a; Table 4).",

            "River inflows were prescribed through BG_Flood's area-discharge mechanism "
            "(Bosserelle et al., 2021), which injects *S*~r~ = *Q*(*t*)/*A*~box~ (m/s) vertically "
            "over rectangular source boxes (discrete grid footprints of 22 × 68 = 1,496, "
            "35 × 35 = 1,225, 34 × 35 = 1,190, and 34 × 35 = 1,190 cells—yielding effective "
            "source areas of 1.35, 1.10, 1.07, and 1.07 km^2 versus nominal 1.20, 1.00, 1.00, and "
            "1.00 km^2 rectangles due to ±15 m boundary-touching cell activation) at zero horizontal "
            "velocity so hydrostatic gradients accelerate flow naturally down the valley slope "
            "without CFL instability. Positioned 5 to >30 km upstream of the five-district plain, "
            "the four boxes deliver 1,710.88 × 10^6 m^3 combined river inflow over 0–105.0 h "
            "(Table 4; Fig. 4a–c): (1) Song Ba Ha mainstem (rising steeply to 5,000 m^3/s at 102 h "
            "and 6,857.14 m^3/s at 105 h; NDPSC, 2022); (2) Song Hinh Reservoir cluster (buffering "
            "an early 4,007.14 m^3/s peak at 15 h under subcritical sheet-flow depth 2.53 m, "
            "median speed 0.59 m/s, and P95 speed 1.06 m/s; without an explicit subterranean "
            "trans-basin powerhouse tunnel on the 30 m surface DEM, water exits over the northern "
            "spillway via the Hinh and Con rivers into the right bank of the Ba River upstream of "
            "Dong Cam, while Ban Thach flooding is driven by intense ERA5 ×2.0 rainfall and "
            "southern Ba River spillover); (3) Ky Lo River at Phu Giang; and (4) Tuy An–Lower Ky "
            "Lo tributary (with its southeastern corner overlapping ~0.18 km^2 of Tuy An upland "
            "margin; Nguyen et al., 2021).",

            "To evaluate the combined geometric–hydraulic conditioning under identical boundary "
            "conditions, BASE (unmodified Copernicus DEM) and CENTRAL (41 cosine-carved B1 reaches "
            "plus 66 local bridge/culvert bottleneck cuts, noting that the 66 cuts contribute only "
            "0.31% [31,283 m^3] of the 10.20 × 10^6 m^3 total excavated volume without a separate "
            "isolated cut-only ablation) were executed with 100% identical rainfall, river "
            "hydrographs, Manning roughness, infiltration, and GPU solver settings across 913,522 "
            "adaptive CFL steps over 0–105.0 h (mean Δ*t* ≈ 0.414 s). Although full solver "
            "integration spans 120 h, NetCDF archival output was restricted by disk budget and "
            "validation timing to 35 three-hourly frames over 3–105 h—completely bracketing the "
            "101.6 h Sentinel-1A SAR overpass—and audited to have 0 negative depths, 0 NaN values, "
            "and mass/elevation consistency |η − (*z* + *h*)| ≤ 0.12 mm across all cells.",
        ]),

        ("3.4. Multi-source validation strategy and quantitative metrics", [
            "Because no single observational dataset captures both basin-wide inundation geometry "
            "and vertical flood depths simultaneously, BASE and CENTRAL were evaluated identically "
            "at the time-synchronized frame *t* = 102 h (06:00 ICT on November 30, 2021, within "
            "24 min of the Sentinel-1A overpass at 05:36 ICT) along two complementary validation "
            "tracks: (1) author-processed Sentinel-1A SAR satellite imagery capturing instantaneous "
            "2D surface-water extent, and (2) published field survey benchmarks compiled from two "
            "independent studies of the November 2021 Phu Yen flood. Flooded land extent was "
            "delineated using the operational depth threshold *h* > 0.3 m on non-permanent land "
            "cells (WF ≤ 0.5; Luong et al., 2024; Nguyen et al., 2023), supplemented by six "
            "sensitivity thresholds from 0.1 m to 5.0 m and a six-class hazard depth "
            "classification (0.3–0.5, 0.5–1.0, 1.0–2.0, 2.0–3.0, 3.0–5.0, and >5.0 m).",

            "Under Track 1 (author-processed remote sensing), pixel-wise spatial agreement was "
            "evaluated across 2,848,260 valid land cells (2,563.43 km^2, excluding the swath gap "
            "over southern Tay Hoa) against the Copernicus Sentinel-1A Interferometric Wide swath "
            "Ground Range Detected / Radiometric Terrain Corrected (IW GRD/RTC, VV polarization) "
            "flood mask acquired at 05:36 ICT on November 30, 2021 (ESA, 2024; Nguyen, 2018). "
            "Following 512-bin Otsu thresholding (−8.83 dB) and permanent-water masking (WF ≤ 0.5), "
            "the unfiltered raw Otsu flood mask spans 574,267 pixels (516.84 km^2). Because steep "
            "western mountain terrain induces radar layover and hillslope shadows that mimic open "
            "water, validation was conducted progressively prior to terrain filtering (HAND ≥ 0 m), "
            "after removing extreme ridge shadows (HAND ≤ 50 m), and after standard hydrologically "
            "grounded filtering at HAND ≤ 15 m (evaluated both across the full 2,563.43 km^2 swath "
            "and within the 1,301.38 km^2 flood-prone HAND ≤ 15 m zone; Donchyts et al., 2016). "
            "Classifying each cell into True Positive (TP), False Positive (FP), False Negative "
            "(FN), and True Negative (TN), performance was quantified via Critical Success Index "
            "(CSI, equivalent to IoU), F1-score, Precision, and Recall (Hawker et al., 2024; "
            "Nguyen et al., 2023):",

            ("EQ", 9),
            ("EQ", 10),

            "Under Track 2 (published field survey benchmarks compiled from peer-reviewed "
            "literature), district-aggregated flood extent and depth distributions across the four "
            "Tuy Hoa Plain administrative units (Tay Hoa, Dong Hoa, Phu Hoa, and Tuy Hoa City) "
            "were first compared against the published 1:10,000 flood map of Le et al. (2022), "
            "which was compiled from Sentinel-1 imagery, 109 GPS/RTK flood-mark measurements, and "
            "detailed topography (total peak extent 310.22 km^2). Second, simulated water surface "
            "elevations η at 102 h were evaluated against 20 post-flood high-water mark records "
            "along the southern Lower Ba River floodplain corridor (109.13°–109.39°E, "
            "12.94°–12.98°N) published by Luong et al. (2024) using mean Bias, linear Pearson "
            "correlation (*R*), Mean Absolute Error (MAE), and Root Mean Square Error (RMSE) to "
            "verify longitudinal water-surface slope trends. Because station coordinates in Luong "
            "et al. (2024) are published to 0.01° precision (~1.1 km positional rounding, "
            "grouping the 20 records into 17 unique coordinates—16 unique floodplain coordinates "
            "plus coastal Point 20—due to three coincident pairs: Marks 5–7, 6–8, and 11–14), "
            "simulated η at each flood mark was extracted reproducibly as the median simulated η "
            "across all wet cells (*h* > 0.1 m) inside a 31 × 31 cell (930 × 930 m, ±450 m) "
            "search window centered on each mark, supplemented by window-size sensitivity testing "
            "from 15 × 15 (±210 m) to 41 × 41 cells (±600 m, bracketing the ±550 m coordinate "
            "rounding radius).",
        ]),
    ]),

    ("4. Results", [
        ("4.1. Synthetic benchmark verification of cosine channel carving and weir protection", [
            "Controlled testing on the 8,192-cell synthetic benchmark channel (992-cell channel "
            "corridor, *t* = 3,600 s) demonstrates the substantial impact of cross-sectional geometry "
            "even when total excavated volume is held strictly constant (Fig. 3d; Table 5). Both "
            "the uniform 2.0 m flat-box excavation (excavated volume 1,785,600.00 m^3; water-depth "
            "RMSE = 0.1750 m; IoU = 0.6000) and the equal-volume flat-bottom excavation "
            "(901,295.03 m^3; RMSE = 0.1753 m; IoU = 0.6000) exhibit elevated errors caused by "
            "artificial vertical bank walls that distort lateral momentum exchange. Replacing the "
            "flat bottom with the raised-cosine trough (Eq. 3) at the identical excavated volume "
            "of 901,295.03 m^3 reduces depth RMSE by 54.33% to 0.0801 m (temporal peak RMSE "
            "reduced from 0.1900 m to 0.0807 m) and elevates spatial inundation IoU (*h* > 0.3 m) "
            "from 0.6000 to 0.7500.",

            "In the companion transverse-structure experiment incorporating a 24-cell weir across "
            "the synthetic channel, leaving the weir unprotected during bathymetric excavation "
            "(901,295.03 m^3) inflated water-depth RMSE to 0.1878 m (temporal peak RMSE 0.1769 m; "
            "IoU = 0.5042) due to artificial drainage across the breached crest. Activating the "
            "rigid zero-lowering lock over the 24 weir cells (886,758.01 m^3) reduced depth RMSE "
            "by 60.28% to 0.0746 m (temporal peak RMSE 0.0697 m) and raised inundation IoU from "
            "0.5042 to 0.8469 (Fig. 3d; Table 5). These controlled results directly validate both "
            "the raised-cosine profile and the 187-cell Dong Cam weir lock deployed in the Phu "
            "Yen basin.",
        ]),

        ("4.2. Spatial river-bed lowering and hydraulic impact on flood conveyance", [
            "Applying the constrained bathymetry protocol to Copernicus DEM GLO-30 in Phu Yen "
            "(CENTRAL) modified 18,385 channel and bottleneck cells (16.55 km^2, representing "
            "0.42% of the 3,969 km^2 computational domain) with a total excavated volume of "
            "10,201,295.70 m^3. Post-processing verification confirmed 0 cells with upward bed "
            "modification, 0 cells breaching the −3.50 m safety floor (minimum carved bed elevation "
            "−1.1469 m), and 100% preservation of all 187 Dong Cam weir cells. Across the 17,373 "
            "channel cells lowered by more than 1 cm (15.64 km^2), bed lowering averaged "
            "0.6522 m (median 0.4705 m), peaking at 1.6469 m along the Lower Ba River thalweg "
            "(Fig. 5a–b).",

            "At *t* = 102 h, the hydrodynamic response across those 17,373 excavated channel "
            "cells satisfies the exact geometric identity (Eq. 4): mean in-channel water depth "
            "increased from 4.6853 m (BASE) to 5.2313 m (CENTRAL, Δ*h* = +0.5460 m), while mean "
            "in-channel water surface elevation decreased by Δη = −0.1062 m (median −0.0732 m; "
            "P05–P95 range −0.352 m to +0.007 m), exactly matching Δ*h* (+0.5460 m) = Δη "
            "(−0.1062 m) − Δ*z* (−0.6522 m). Across all 585,918 off-channel cells wet in both "
            "runs, mean depth dropped slightly by −0.020 m (P05 = −0.119 m). Magnified "
            "difference maps over the Tuy Hoa Plain (Fig. 5c–d) reveal a continuous blue ribbon "
            "of deepened in-channel flow (+0.5 to >+1.2 m) flanked by light-orange zones of "
            "reduced overbank flood depth (−0.05 to −0.25 m) across northern Phu Hoa and southern "
            "Tay Hoa rice fields, accompanied by a coherent 10–25 cm water-surface drawdown "
            "extending downstream from the Dong Cam weir toward the coast alongside a localized "
            "near-estuary stage increase (Δη > +0.005 m across 10.26 km^2 northeast of the "
            "Da Dien mouth, including 6.57 km^2 of land [WF ≤ 0.5] plus 3.69 km^2 of estuarine "
            "and coastal water; mean +1.8 cm, P95 +2.3 cm, and maximum +7.5 cm) that is likely "
            "associated with faster downstream flood-wave delivery through the deepened Ba River "
            "channel into a constricted estuary mouth and warrants future verification using "
            "surveyed estuarine cross-sections and dynamic tidal boundaries. Reach-level GeoPackage "
            "SQL ranking confirms that all eight B1 reaches with the strongest stage drawdown "
            "(Δη = −0.207 to −0.354 m, peaking at −0.354 m on reach 41348477) lie along the "
            "middle–lower Ba River (basin-reach mean Δη = −0.148 m, versus −0.005 m on Ban Thach "
            "and 0.000 m on Ky Lo), whereas the six deepest-carved estuarine reaches near Da Dien "
            "(*d* = 1.644–1.647 m) gain +0.76 to +1.19 m in water depth while exhibiting modest "
            "drawdown (−0.049 to −0.097 m, shifting to +0.010 m at mouth reach 41347969) under "
            "coastal backwater control.",

            "Across the full 0–105.0 h analysis window, both runs satisfy global volume balance "
            "closure. Combined hydrometeorological water input totals 3,079.03 × 10^6 m^3 "
            "(1,710.88 × 10^6 m^3 from the four river boxes plus 1,368.15 × 10^6 m^3 from ERA5 "
            "×2.0 rainfall). Total domain water storage increases from 794.47 × 10^6 m^3 (BASE) "
            "and 796.48 × 10^6 m^3 (CENTRAL) at *t* = 0 to 3,782.14 × 10^6 m^3 and "
            "3,783.80 × 10^6 m^3 at *t* = 105 h (+2,987.67 and +2,987.33 × 10^6 m^3 net storage "
            "gain, with floodable land WF ≤ 0.5 storing 9.71 × 10^6 m^3 less water in CENTRAL: "
            "+1,221.18 vs. +1,230.89 × 10^6 m^3). After subtracting cumulative infiltration "
            "(0.066 × 10^6 m^3), net outflow across the Type 2 open marine boundaries equals "
            "91.30 × 10^6 m^3 (2.97% of total input) in BASE and 91.63 × 10^6 m^3 (2.98%) in "
            "CENTRAL.",

            "Enhanced in-channel conveyance consistently reduced overbank floodplain inundation "
            "across all seven evaluated depth thresholds (Fig. 6). At the primary mapping "
            "threshold (*h* > 0.3 m), inundated land area decreased by −4.99 km^2 (−0.93%), from "
            "537.44 km^2 in BASE to 532.45 km^2 in CENTRAL, reaching a maximum relative reduction "
            "of −5.51 km^2 (−1.23%, from 449.28 to 443.77 km^2) at *h* > 0.5 m, while deep "
            "inundation (*h* > 1.0 m to >5.0 m) declined steadily by −3.40 km^2 (−1.09%) to "
            "−0.36 km^2 (−0.74%). Roughly 92.8% of the primary overbank reduction (−4.63 of "
            "−4.99 km^2, from 312.31 to 307.68 km^2) concentrated on the low-lying coastal "
            "floodplain (*z*~b~ < 25 m) versus −0.36 km^2 on upland hillslopes (Table 7). "
            "Sensitivity testing across permanent-water mask cutoffs (WF ≤ 0.1, 0.5, and 0.9) "
            "confirms that while absolute flooded area shifts monotonically (522.77, 537.44, and "
            "551.57 km^2 in BASE versus 517.79, 532.45, and 546.59 km^2 in CENTRAL), the "
            "bathymetry-induced overbank reduction remains invariant (−4.97, −4.99, and "
            "−4.98 km^2). Within the four-district Tuy Hoa Plain, reductions concentrated "
            "primarily in Tay Hoa (−2.56 km^2) and Phu Hoa (−1.56 km^2).",
        ]),

        ("4.3. Spatiotemporal flood propagation, flow dynamics, and flood depth mapping", [
            "Across the 35 archived NetCDF frames (3–105 h), the GPU simulation captures four "
            "distinct physical phases of the November 26–30, 2021 flood event (Fig. 7; Table 6). "
            "During Phase 1 (3–15 h, early onset), rapid inflow peaking at 4,007.14 m^3/s at the "
            "Song Hinh reservoir box expands domain-wide inundated land (*h* > 0.3 m) from "
            "16.17 km^2 to 52.29 km^2; however, 43.91 km^2 remains confined to upstream mountain "
            "valleys (26.28 km^2 in Song Hinh and 12.35 km^2 in Dong Xuan), leaving only "
            "8.38 km^2 lightly inundated inside the lower five-district plain while the Tuy Hoa "
            "delta stays dry (Fig. 7a). During Phase 2 (15–48 h, rapid expansion), sustained "
            "ERA5 ×2.0 rainfall combined with advancing Ba and Hinh flood waves triggers bankfull "
            "overtopping at *t* = 30 h (196.64 km^2 domain-wide; Fig. 7b), surges rapidly across "
            "the Ba and Ky Lo floodplains through *t* = 39 h (359.52 km^2; Fig. 7c), and reaches "
            "399.47 km^2 by 48 h (water volume on land 683.42 × 10^6 m^3) with mean in-channel "
            "speed rising to 0.810 m/s. During Phase 3 (48–96 h, secondary expansion and near-peak "
            "ponding), a second rainfall pulse expands inundated land to 451.72 km^2 at *t* = 57 h "
            "(Fig. 7d) before overbank flows fill the low-lying agricultural basins of Phu Hoa, "
            "Tay Hoa, Dong Hoa, Tuy Hoa City, and Tuy An at *t* = 84 h (514.75 km^2; Fig. 7e), "
            "expanding deep inundation (*h* > 1.0 m) from 187.42 km^2 (48 h) to 299.38 km^2 (96 h) "
            "and driving land-stored water volume past 1,118.97 × 10^6 m^3. During Phase 4 "
            "(96–105 h, mainstem surge), escalating Song Ba Ha discharges (2,000 to 5,000 m^3/s at "
            "102 h and 6,857.14 m^3/s at 105 h) boost mean in-channel velocity to 1.100 m/s and "
            "mean in-channel unit discharge by 50.6% (from 5.465 to 8.231 m^2/s), bringing total "
            "inundated land to 532.45 km^2 at 102 h and 540.14 km^2 at 105 h (Fig. 7f–g). Small "
            "positive area differences at 3–9 h (+0.221, +0.172, and +0.139 km^2 at quiescent "
            "speed |*U*| = 0.001 m/s) arise solely from 246 coastal carved cells coded WF ≤ 0.5 "
            "receiving static initial stage *z*~s,init~ = 1.0 m at *t* = 0; net floodplain "
            "reduction by CENTRAL turns consistently negative from 18 h onward, reaching "
            "−4.99 km^2 at 102 h and −5.06 km^2 at 105 h (Fig. 7h). Full 35-frame animations of "
            "flood propagation and velocity/unit-discharge evolution over 3–105 h are archived "
            "as supplementary digital files.",

            "Hydrodynamic regime partitioning at *t* = 102 h highlights a pronounced physical contrast "
            "between high-momentum channel corridors and stagnant coastal floodplain detention "
            "zones (Fig. 8a–b; Table 7). Along the 15.64 km^2 of excavated river channels, deep "
            "flows (mean *h* = 5.231 m) and high velocities (median |*U*| = 0.895 m/s; 95th "
            "percentile 2.903 m/s) concentrate flood conveyance along the Ba River toward Da Dien "
            "Estuary and the Ban Thach River toward Da Nong Estuary. Within these channels, "
            "CENTRAL elevates mean unit discharge *q* by +9.07% relative to BASE (6.735 versus "
            "6.175 m^2/s). Conversely, across the 307.68 km^2 of low-lying floodplain "
            "(*z*~b~ < 25 m), although mean depth reaches 2.473 m, median velocity is only "
            "0.026 m/s and mean unit discharge is 0.451 m^2/s—fifteen times smaller than in-channel "
            "conveyance—reflecting slow, backwater-impeded drainage behind coastal dunes and "
            "transport corridors.",

            "The resulting six-class flood depth map across the Tuy Hoa Plain at 102 h (Fig. 8c; "
            "Table 7) shows that moderate-to-deep flooding dominates the delta. The two largest "
            "classes are 0.5–1.0 m (135.90 km^2, 25.52% of flooded land in CENTRAL) and 1.0–2.0 m "
            "(126.71 km^2, 23.80%), while deep inundation exceeding 1.0 m covers 307.87 km^2 "
            "(57.82%). Deep pockets of 3.0–5.0 m (63.67 km^2) occur in ancient floodplain "
            "depressions of Tay Hoa, Dong Hoa, and the lower Ky Lo–Tuy An basin, whereas "
            "near-estuary zones in Tuy Hoa City experience shallower depths (1.0–2.0 m) due to "
            "direct marine outflow. Relative to BASE, CENTRAL reduces inundated area in every "
            "depth class ≥ 0.5 m (largest decreases in 0.5–1.0 m by −2.11 km^2 and 1.0–2.0 m by "
            "−1.60 km^2), while the shallowest margin class (0.3–0.5 m) increases slightly by "
            "+0.52 km^2 as receding water levels transition downward from deeper classes.",

            "Intersecting the 102 h CENTRAL depth and unit-discharge fields with 10 m ESA "
            "WorldCover 2021 pixel fractions inside flooded 30 m land cells (WF ≤ 0.5, "
            "*h* > 0.3 m) quantifies direct flood exposure and four-level composite hazard across "
            "the domain (Fig. 11; Table 9). Across all floodable land (532.45 km^2), inundation "
            "affects 1,232.1 ha of built-up area (507.7 ha exceeding 1.0 m depth; 1,204.2 ha across "
            "the eight primary Phu Yen flood districts)—led by Tuy Hoa City (337.7 ha, 17.5% of "
            "city built-up land), Tuy An (233.8 ha, 15.6%), Dong Hoa (198.7 ha, 11.2%), and "
            "Dong Xuan (194.7 ha, 60.2%)—and 22,454.4 ha of cropland (13,455.3 ha exceeding "
            "1.0 m; 22,296.9 ha across the eight districts, where CENTRAL reduces flooded cropland "
            "by 431.2 ha relative to BASE at 102 h), led by Tay Hoa (5,211.2 ha), Dong Hoa "
            "Jointly classifying water depth *h* and fast-flow unit discharge *q* = *h*·|*U*| "
            "delineates 61.85 km^2 (11.62%) in Level 1 Low hazard, 117.53 km^2 (22.07%) in Level 2 "
            "Moderate hazard, 121.29 km^2 (22.78%) in Level 3 High hazard, and 231.78 km^2 "
            "(43.53%) in Level 4 Very High hazard; relative to depth-only *h* > 2.0 m "
            "(181.16 km^2), incorporating the dynamic criterion *q* > 1.5 m^2/s elevates an "
            "additional 50.62 km^2 (56,245 cells: 49.78 km^2 in upland torrents and 0.84 km^2 "
            "along lowland riverbanks, exposing 13.59 ha of built-up land and 101.15 ha of "
            "cropland) into Level 4, bringing combined High–Very High corridors to 353.07 km^2 "
            "(66.31%; 516.0 ha residential and 13,538.1 ha cropland).",
        ]),

        ("4.4. Multi-source validation against Sentinel-1A SAR and published field datasets", [
            "Under Track 1, pixel-wise evaluation against the Sentinel-1A SAR flood mask "
            "(05:36 ICT November 30, 2021) across 2,848,260 valid cells (2,563.43 km^2) shows "
            "that both BASE and CENTRAL capture the core inundation footprint across the Tuy Hoa, "
            "Phu Hoa, Dong Hoa, and Ban Thach floodplains, with simulated swaths (500.89 and "
            "495.92 km^2) closely tracking the 516.84 km^2 raw Otsu SAR observation (Fig. 9a; "
            "Table 8). On the unfiltered Otsu mask (HAND ≥ 0 m), BASE attains CSI = 38.55%, "
            "F1 = 55.65%, Precision = 56.53%, and Recall = 54.79%, while CENTRAL attains "
            "CSI = 38.27% (−0.28 percentage points; conditional 95% block-bootstrap CI of ΔCSI: "
            "−0.41% to −0.16% across 318 spatial blocks, 1,000 resamples, for the fixed SAR "
            "observation and evaluation mask), F1 = 55.36% (−0.29 pp), Precision = 56.53% "
            "(0.00 pp), and Recall = 54.24% (−0.55 pp), eliminating 2,370 False Positive cells "
            "(−2.13 km^2) along floodplain margins while shifting 3,159 shallow edge cells below "
            "the 0.3 m cutoff (+2.84 km^2 FN).",

            "Progressive topographic filtering demonstrates how western hillslope radar shadows "
            "depress unfiltered SAR scores (Fig. 9b–c; Table 8 Part A). Even above 50 m height "
            "above drainage (HAND > 50 m), the raw Otsu mask contains 62.06 km^2 (12.01%) of "
            "spurious ridge-shadow pixels; applying the standard HAND ≤ 15 m hydrological filter "
            "(Donchyts et al., 2016) removes 105.54 km^2 (20.42%) of hillslope shadow "
            "artifacts—91.28% (96.34 km^2) of which is confirmed completely dry in both BASE and "
            "CENTRAL, while the remaining 8.72% (9.20 km^2) occupies steep headwater gullies "
            "upstream of the 500-cell (0.45 km^2) D8 initiation threshold—retaining 411.30 km^2 "
            "of valley and floodplain inundation (Fig. 9b, b'). Because non-physical FN artifacts "
            "in the SAR reference mask are excluded (while the hydrodynamic fields themselves "
            "remain identical), full-swath CSI increases by +4.38 pp to 42.93% (BASE) and 42.63% "
            "(CENTRAL), F1 to 60.07% and 59.78%, and Recall by nearly +12 pp to 66.62% and "
            "65.92%. Within the flood-prone HAND ≤ 15 m lowland zone (1,301.38 km^2; Fig. 9c, c'), "
            "CSI reaches 47.79% (BASE) and 47.48% (CENTRAL; F1 = 64.68% and 64.38%); across both "
            "raw and HAND-filtered masks, BASE remains 0.28–0.70 pp higher in CSI, F1, and Recall "
            "due to marginal shallow cells dropping below 0.3 m, while lowland Precision in the "
            "HAND ≤ 15 m zone is nearly identical between CENTRAL (62.91%) and BASE (62.85%, "
            "+0.06 pp).",

            "Under Track 2, comparison against the published 109-point GPS/RTK flood map of "
            "Le et al. (2022) across the four Tuy Hoa Plain districts demonstrates exact "
            "agreement in district-scale flood severity ranking for both BASE and CENTRAL "
            "(Fig. 10a; Table 8 Part B): Tay Hoa (112.80 and 110.24 km^2 versus 127.04 km^2 "
            "published) > Dong Hoa (70.01 and 69.51 km^2 versus 89.38 km^2) > Phu Hoa (57.10 "
            "and 55.53 km^2 versus 66.72 km^2) > Tuy Hoa City (35.68 and 35.64 km^2 versus "
            "27.08 km^2). Combined four-district inundated area at 102 h (*h* > 0.3 m) reaches "
            "275.58 km^2 in BASE (88.8% of the 310.22 km^2 peak published envelope) and "
            "270.93 km^2 in CENTRAL (87.3%, reducing overbank area across the four districts "
            "by 4.65 km^2 relative to BASE; low-elevation delta totals at *z*~b~ < 25 m and "
            "*h* > 0.1 m reach 258.93 and 255.61 km^2, respectively). Simulated depth "
            "distributions (predominantly 0.5–3.0 m across rice plains, 3.0–5.0 m in Tay "
            "Hoa–Dong Hoa depressions, and 1.0–2.0 m near Da Dien Estuary) likewise match the "
            "published field summary of Le et al. (2022).",

            "Finally, comparison against the 20 published field-surveyed flood-mark records along "
            "the Lower Ba River (Luong et al., 2024, descending longitudinally from 17.60 m "
            "upstream to 4.08–5.77 m near the estuary) yields strong linear correlations across "
            "the entire dataset: *R* = 0.8587 (Bias = −2.06 m, MAE = 2.69 m, RMSE = 2.90 m) for "
            "BASE and *R* = 0.8583 (Bias = −2.08 m, MAE = 2.70 m, RMSE = 2.92 m) for CENTRAL, or "
            "*R* = 0.847 (Bias = −1.99 m, MAE = 2.73 m, RMSE = 2.97 m) across the 17 unique "
            "coordinates in CENTRAL (Fig. 10b; Table 8 Part C). ST_Within overlay places "
            "14 floodplain marks in Tay Hoa District (Bias = −2.72 m) and 6 marks in Dong Hoa "
            "Town (5 floodplain marks with Bias = −1.96 m plus coastal outlier Point 20). Isolating "
            "Point 20 in eastern Dong Hoa—where 0.01° (~1.1 km) coordinate rounding in the "
            "published table places the extraction point atop a coastal sand dune (DEM = 13.47 m, "
            "window median 11.86 m versus 5.62 m observed flood mark; Bias = +6.24 m)—elevates "
            "the correlation across the remaining 19 floodplain records to *R* = 0.9838 for BASE "
            "(MAE = 2.50 m, RMSE = 2.61 m, mean bias −2.50 m) and *R* = 0.9836 for CENTRAL "
            "(MAE = 2.52 m, RMSE = 2.63 m, mean bias −2.52 m; on the 16 unique floodplain "
            "coordinates, CENTRAL gives Bias = −2.51 m, RMSE = 2.63 m, *R* = 0.983). Window-size "
            "sensitivity testing from 15 × 15 (±210 m) to 41 × 41 cells (±600 m) demonstrates high "
            "stability (Bias = −2.45 to −2.54 m, RMSE = 2.54–2.63 m, *R* = 0.983–0.986), confirming "
            "that high *R* validates the simulated longitudinal water-surface slope trend rather "
            "than absolute peak stage accuracy. Simulated 102 h water surfaces lie systematically "
            "below the post-event peak flood-mark envelope at all 19 floodplain stations. Relative "
            "to BASE, CENTRAL lowers window-median η by 3–14 cm (−0.030 to −0.139 m) across the "
            "11 main Ba River floodway stations inside Tay Hoa (Marks 2–8, 10, "
            "15, 18, and 19), while five lower coastal stations (Marks 9, 11, 13, 14, and 16) "
            "vary within ±1.4 cm (−0.014 to +0.002 m) and coastal-dune outlier Point 20 is "
            "unchanged (0.0 cm). Conversely, three stations near tributary and footslope margins "
            "exhibit localized window-median increases (Mark 1: +25.3 cm at *Z*~obs~ = 14.11 m, "
            "clearly visible in Fig. 10b; Mark 12: +11.0 cm; Mark 17: +5.6 cm) caused by "
            "wet-cell sampling shifts within the ±450 m search window on sloped valley-margin "
            "terrain: as 15, 59, and 27 lower-elevation peripheral cells drain below the 0.1 m "
            "wet threshold in CENTRAL, the remaining higher-elevation wet cells elevate the "
            "window median even though shared wet cells in all three windows remain flat or "
            "drop (median local Δη = −0.1, −10.7, and −18.0 cm at Marks 1, 12, and 17, "
            "respectively; >98% of shared cells satisfy Δη ≤ 0).",
        ]),
    ]),

    ("5. Discussion", [
        ("5.1. Physical significance of constrained bathymetry correction and coastal drainage bottlenecks", [
            "The synthetic benchmark and Phu Yen paired simulations collectively reveal that "
            "channel cross-sectional shape and structural constraints are as critical as excavated "
            "volume when correcting satellite DSMs for 2D hydrodynamic modeling. Even when holding "
            "excavated volume strictly identical (901,295.03 m^3), replacing rectangular flat-"
            "bottom burning with a raised-cosine trough cuts water-depth RMSE by more than half "
            "(−54.33%) because smooth bank transitions preserve realistic hydraulic radius scaling "
            "and avoid artificial lateral shear discontinuities at the bankline. This finding "
            "extends recent assessments of bathymetric uncertainty in 2D flood modeling (Nguyen "
            "et al., 2026) by demonstrating a practical, automated parameterization requiring only "
            "global HydroRIVERS discharges and multi-decadal persistent surface-water masks "
            "(Pekel et al., 2016).",

            "Equally important for operational GIS-to-GPU workflows are the two explicit safety "
            "constraints introduced here. Without the 187-cell Dong Cam weir lock, automatic "
            "channel carving breaches the diversion crest and triggers artificial upstream "
            "drainage—mirroring the 60.28% RMSE degradation observed when the 24-cell synthetic "
            "weir was left unprotected. Similarly, clamping estuarine excavation at −3.50 m "
            "(0.50 m above BG_Flood's minmask = −4.00 m) prevents accidental deactivation of "
            "coastal outflow cells during GPU block construction (Bosserelle et al., 2021). In "
            "the Tuy Hoa Plain, restoring 10.20 × 10^6 m^3 of submerged channel storage across "
            "0.42% of the computational domain (representing only 0.87% of the "
            "1,173.18 × 10^6 m^3 of floodwater stored on floodable land at 102 h) elevates "
            "in-channel unit discharge by +9.07%, lowers water stages by 10–25 cm downstream of "
            "Dong Cam, and relieves 4.99 km^2 of overbank flooding. Because excavated channel "
            "volume is tiny relative to floodplain storage and a 15-fold disparity in unit "
            "discharge separates carved river channels (6.735 m^2/s) from low-lying floodplains "
            "(0.451 m^2/s), channel conveyance improvements alone yield modest (~1%) domain-wide "
            "extent reductions during extreme floods: once floodwaters overtop the banks, "
            "inundation persistence is governed primarily by coastal topographic confinement "
            "behind Highway 1A, the railway embankment, and seaward sand dunes (Le et al., 2022; "
            "Luong et al., 2024).",
        ]),

        ("5.2. Interpreting multi-source validation discrepancies and two-track complementarity", [
            "Separating validation into author-processed Sentinel-1A SAR diagnostics (Track 1) "
            "and published field benchmarks compiled from literature (Track 2) resolves both the "
            "minor −0.28 percentage-point raw SAR CSI trade-off (38.27% versus 38.55%) and the "
            "apparent under-prediction of urban settlements. On the unfiltered SAR mask, holding "
            "meteorological forcing (ERA5 ×2.0) and floodplain Manning roughness strictly identical "
            "between BASE and CENTRAL causes stage lowering along agricultural fringes to shift "
            "3,159 marginal cells below the 0.3 m cutoff (TP → FN) while removing 2,370 False "
            "Positive cells (−2.13 km^2); simultaneously, C-band SAR double-bounce backscatter in "
            "flooded villages and orchards misses inundation inside settlements, inflating apparent "
            "model False Positives (Hawker et al., 2024; Le et al., 2022). However, applying the "
            "30 m D8 HAND ≤ 15 m terrain filter (Donchyts et al., 2016) demonstrates that 20.42% "
            "(105.54 km^2) of raw SAR water reflects hillslope radar shadow (>15 m above local "
            "streams, 91.28% confirmed dry in both hydrodynamic runs), raising full-swath CSI by "
            "+4.38 pp (to 42.93% BASE and 42.63% CENTRAL) and isolating the flood-prone delta "
            "(47.79% and 47.48% CSI), where CENTRAL (62.91%) and BASE (62.85%) exhibit comparable "
            "lowland Precision. Positioning this open-data GPU solver alongside surveyed-cross-"
            "section 1D/2D HEC-RAS modeling (Luong et al., 2024) and static 1:10,000 RTK mapping "
            "(Le et al., 2022) shows that physically grounded 30 m hydrodynamic simulations supply "
            "continuous hourly extent, depth, and momentum fields across data-scarce coastal plains "
            "without requiring full-corridor bathymetric surveys.",

            "The systematic offsets against Track 2 published field datasets are physically "
            "consistent with hydrograph timing, DEM urban rooftop bias, and vertical reference-frame "
            "differences. Total simulated four-district extent at 102 h (275.58 and 270.93 km^2) "
            "lies 11–13% below the 310.22 km^2 peak published map of Le et al. (2022) because the "
            "RTK synthesis interpolates the post-flood peak envelope across all depths (*h* > 0 m), "
            "whereas 102 h represents the morning rising limb (*Q* = 5,000 m^3/s) with a 0.3 m "
            "cutoff. Conversely, Tuy Hoa City's solitary positive surplus (+8.56 km^2; 35.64 vs. "
            "27.08 km^2 in CENTRAL) arises from three reinforcing factors: (i) unresolved urban "
            "storm-sewer drains and narrow Highway 1A culverts on the 30 m grid retain direct "
            "rain-on-grid ponding; (ii) Copernicus DSM rooftop elevations introduce localized "
            "false terrain depressions in built-up blocks (Hawker et al., 2024); and (iii) Sentinel-1 "
            "inputs used inside Le et al. (2022) under-detect shallow street-level flooding amid "
            "dense buildings. Likewise, the 2.50–2.52 m mean negative vertical offset (RMSE = "
            "2.61–2.63 m) across the 19 floodplain flood marks of Luong et al. (2024) reflects both "
            "the phase gap between the morning 5,000 m^3/s discharge and the documented 9,400 m^3/s "
            "afternoon spillway peak (NDPSC, 2022) and potential vertical datum offset between "
            "Copernicus DEM's EGM2008 geoid and Vietnam's national Hon Dau elevation datum, while "
            "the strong longitudinal correlation (*R* = 0.984, stable at 0.983–0.986 across "
            "15 × 15 to 41 × 41 cell windows) verifies the simulated basin-wide water-surface slope "
            "trend and exposes how 0.01° (~1.1 km) table coordinate rounding shifts Point 20 onto "
            "a 13.47 m coastal sand dune.",
        ]),

        ("5.3. Model limitations and future research directions", [
            "Four key limitations define the scope of the present open-data modeling framework "
            "and motivate targeted refinements. First, archiving terminated at 105 h (35 frames) "
            "along the rising limb, excluding the afternoon peak spillway release (~9,400 m^3/s) "
            "and post-peak recession phase; extending simulations to 144–168 h will enable direct "
            "peak-to-peak validation against high-water marks (reconciled to a common vertical datum "
            "between EGM2008 and Hon Dau) and recession tracking. Second, estimating reach depth *d* "
            "from HydroRIVERS long-term mean discharge provides a scalable proxy in ungauged "
            "corridors but cannot replace measured cross-sections (such as the 59 surveyed sections "
            "used by Luong et al., 2024), while separating open-channel water cells (*n* = "
            "0.033 s/m^1/3) and bare/sand lands (class 60; 25.30 km^2, 0.64% of domain) from the "
            "coastal-plain ×1.5 roughness multiplier band and calibrating explicit IL/CL soil "
            "moisture losses for early-season dry-soil storms will refine estuarine drainage "
            "timing. Third, Copernicus DEM GLO-30 retains residual surface-model bias over dense "
            "built-up blocks and canopy cover relative to bare-earth 1:2,000–1:10,000 topography, "
            "and the 30 m grid does not explicitly resolve sub-grid highway culverts or the "
            "subterranean Song Hinh diversion tunnel toward the Ban Thach watershed. Fourth, "
            "spatially uniform bias-adjusted ERA5 rainfall (×2.0) smooths orographic storm cores, "
            "and a fixed 1.0 m coastal stage initialization neglects astronomical tides and storm "
            "surge at the Da Dien and Da Nong estuaries (warranting surveyed estuarine cross-"
            "sections to test near-mouth stage rises). Future work should leverage the validated "
            "GPU hydrodynamic engine and standardized OGC GeoPackage schema "
            "(PhuYen_Flood_BGFlood_2021.gpkg) to generate calibrated multi-scenario ensembles "
            "spanning diverse design rainstorms, reservoir operations, and tidal boundaries—fused "
            "with harmonized 30 m GIS features (carved DEM, slope, HAND, Manning *n*, distance to "
            "channel)—to train Geospatial Artificial Intelligence (GeoAI) surrogate models for "
            "rapid flood screening and WebGIS dissemination.",
        ]),
    ]),

    ("6. Conclusions", [
        (None, [
            "This study developed and validated an open-data, GPU-accelerated two-dimensional "
            "hydrodynamic flood depth mapping workflow combining Copernicus DEM GLO-30, "
            "constrained raised-cosine river bathymetry correction, and the BG_Flood Shallow "
            "Water Equations solver for the November 26–30, 2021 flood in Phu Yen Province, "
            "Central Vietnam. The main conclusions are summarized as follows:",

            "(1) A harmonized 30 m Master Grid geospatial database (2,100 × 2,100 cells; "
            "3,969 km^2 on WGS 84 / UTM Zone 49N and EGM2008 vertical datum) integrating Copernicus "
            "DEM, terrain slope, 30 m D8 HAND, ESA WorldCover-derived Manning roughness and "
            "infiltration parameters, permanent water fractions, bias-adjusted ERA5 rainfall, and "
            "four area-discharge river inflow boxes into a standardized OGC GeoPackage "
            "(PhuYen_Flood_BGFlood_2021.gpkg; 31/31 layers portable in QGIS 3.44) enabled stable "
            "single-GPU simulation across 17,424 active 16 × 16 blocks (~14.89 GB VRAM; 913,522 "
            "CFL steps; global volume balance closure with 91.30–91.63 × 10^6 m^3 marine outflow) "
            "with 0.0 m corner-to-center registration error.",

            "(2) The proposed raised-cosine river bathymetry correction across 41 natural "
            "reaches (width ≥ 60 m; 102.82 km) and 66 local bottleneck cells (CENTRAL; "
            "10.20 × 10^6 m^3 excavated volume)—enforced with a −3.50 m coastal safety floor and "
            "a rigid 187-cell Dong Cam weir lock—reduced synthetic benchmark depth RMSE by "
            "54.33% relative to equal-volume flat-bottom excavation (IoU rising from 0.6000 to "
            "0.7500), while weir locking reduced RMSE by 60.28% (IoU rising from 0.5042 to "
            "0.8469). In Phu Yen at 102 h, CENTRAL increased mean in-channel unit discharge by "
            "+9.07% (6.175 to 6.735 m^2/s), lowered in-channel water surface elevation by 0.106 m "
            "(concentrated along the middle–lower Ba River corridor down to −0.354 m per reach), "
            "and reduced overbank floodplain inundation (>0.3 m) by 4.99 km^2 (92.8% on the "
            "low-lying coastal plain; peaking at −5.51 km^2 or −1.23% for *h* > 0.5 m) relative to "
            "the unmodified BASE DEM.",

            "(3) Time-resolved 3–105 h simulation reproduced four physical flood propagation "
            "phases (inundated land expanding from 16.17 to 540.14 km^2), quantified a 15-fold "
            "conveyance contrast between high-velocity river channels (median |*U*| = 0.895 m/s) "
            "and slow-draining alluvial floodplains (0.026 m/s), and yielded a 30 m six-class "
            "flood depth map (57.82% exceeding 1.0 m at 102 h), composite *h*–*q* hazard "
            "zonation classifying 353.07 km^2 (66.31%) as High–Very High hazard, and direct "
            "exposure of 1,232.1 ha of built-up land and 22,454.4 ha of cropland.",

            "(4) Two-track validation of both BASE and CENTRAL confirmed physical consistency: "
            "under Track 1 (author-processed Sentinel-1A SAR), contingency agreement reached raw "
            "Otsu CSI = 38.55% (BASE) and 38.27% (CENTRAL, −2.13 km^2 fewer False Positives), "
            "increasing by +4.38 pp to 42.93% and 42.63% full-swath (47.79% and 47.48% inside the "
            "flood-prone HAND ≤ 15 m zone, with comparable Precision of 62.85% and 62.91%) once "
            "105.54 km^2 of western hillslope radar shadows were removed. Under Track 2 (published "
            "field benchmarks), simulations reproduced the four-district RTK severity hierarchy of "
            "Le et al. (2022) (275.58 and 270.93 km^2 versus 310.22 km^2 published peak) and "
            "achieved linear correlation *R* = 0.86 across 20 flood-mark records (17 unique "
            "coordinates; *R* = 0.984 across 19 floodplain records / 16 unique coordinates) of "
            "Luong et al. (2024), verifying the basin-wide water-surface slope trend. Coupling "
            "this validated GPU engine and OGC GeoPackage schema with multi-scenario ensembles "
            "provides a foundation for GeoAI surrogate modeling and rapid flood hazard mapping in "
            "Central Vietnam.",
        ]),
    ]),
]

ACKNOWLEDGMENTS = (
    "The authors thank the School of Aerospace Engineering, VNU University of Engineering "
    "and Technology, Hanoi, Vietnam, for providing computational laboratory GPU resources "
    "and academic support throughout this study. The authors also acknowledge the open-access "
    "data providers and open-source software communities behind Copernicus DEM GLO-30, "
    "Sentinel-1, ESA WorldCover, ECMWF ERA5, HydroRIVERS, JRC Global Surface Water, "
    "HAND, HydroMT, QGIS, GDAL/Rasterio, and BG_Flood (NIWA). This research "
    "received no external commercial funding."
)

AUTHOR_CONTRIBUTIONS = (
    "Ta-Phong Vo: Conceptualization, Methodology, Software, Geospatial Data Curation, "
    "Hydrodynamic Modeling, Formal Analysis, Visualization, Writing – Original Draft. "
    "Minh-Cuong Ha: Supervision, Conceptualization, Methodological Guidance, Writing – Review "
    "& Editing. Tich-Phuc Hoang: Supervision, Hydrodynamic Modeling Guidance, Validation "
    "Review, Writing – Review & Editing. All authors have read and approved the final "
    "manuscript."
)

CONFLICT_OF_INTEREST = (
    "The authors declare that they have no known competing financial interests or personal "
    "relationships that could have appeared to influence the work reported in this paper."
)

DATA_AVAILABILITY = (
    "All input geospatial and hydrometeorological datasets used in this study are publicly "
    "available from their respective open-access repositories cited in Table 1 and the "
    "References section. Configuration scripts, verification test suites, reproducible QGIS "
    "packaging utilities, derived summary tables, and instructions for generating the "
    "standardized OGC GeoPackage (PhuYen_Flood_BGFlood_2021.gpkg), portable QGIS 3.44 "
    "project (PhuYen_Flood_BGFlood_2021.qgz), and 35-frame (3–105 h) animations of "
    "flood propagation (Mo_phong_lan_truyen_lu_PhuYen_3h_105h.mp4) and velocity/unit-"
    "discharge evolution (Mo_phong_dong_chay_van_toc_TuyHoa_3h_105h.mp4) are openly "
    "archived under the GNU General Public License v3.0 at "
    "https://github.com/FengProfessor/PhuYen-BGFlood-Bathymetry."
)

# Strictly alphabetized (no numbering!), full journal names, VJES style matching
# submissions.html & text-Chi et al 2015.doc & VJES_25581_advisor_paper.pdf.
REFERENCES = [
    (
        "Bosserelle, C., Lane, E., Harang, A., 2021. BG-Flood: A GPU adaptive, open-source, "
        "general inundation hazard model. In: Proceedings of the Australasian Coasts & Ports "
        "2021 Conference: Te Oranga Takutai, Adapt and Thrive, Christchurch, New Zealand, New "
        "Zealand Coastal Society, pp. 152–158. Official GitHub repository and wiki manual: "
        "https://github.com/CyprienBosserelle/BG_Flood (accessed December 6, 2026)."
    ),
    (
        "Copernicus Programme, 2022. Copernicus Digital Elevation Model (GLO-30) Public "
        "Dataset Technical Readme. European Space Agency / Sinergise Open Data Registry, "
        "https://copernicus-dem-30m.s3.amazonaws.com/readme.html (accessed December 6, 2026)."
    ),
    (
        "Cucchi, M., Weedon, G.P., Amici, A., Bellouin, N., Lange, S., Müller Schmied, H., "
        "Hersbach, H., Buontempo, C., 2020. WFDE5: bias-adjusted ERA5 reanalysis data for "
        "impact studies. Earth System Science Data, 12(3), 2097–2120. "
        "https://doi.org/10.5194/essd-12-2097-2020."
    ),
    (
        "Delestre, O., Lucas, C., Ksinant, P.-A., Darboux, F., Laguerre, C., Vo, T.-N.-T., "
        "James, F., Cordier, S., 2013. SWASHES: A compilation of shallow water analytic "
        "solutions for hydraulic and environmental studies. International Journal for "
        "Numerical Methods in Fluids, 72(3), 269–300. https://doi.org/10.1002/fld.3741."
    ),
    (
        "Deltares, 2024. HydroMT River Bathymetry Process Module "
        "(hydromt/model/processes/rivers.py). Deltares Open-Source GitHub Repository, "
        "https://github.com/Deltares/hydromt/blob/main/hydromt/model/processes/rivers.py "
        "(accessed December 6, 2026)."
    ),
    (
        "Donchyts, G., Winsemius, H., Schellekens, J., Erickson, T., Gao, H., Savenije, H., "
        "van de Giesen, N., 2016. Global 30m Height Above the Nearest Drainage (HAND). "
        "Geophysical Research Abstracts, 18, EGU2016-17445-3, "
        "https://doi.org/10.13140/RG.2.1.3956.8880; Google Earth Engine Community Catalog, "
        "https://gee-community-catalog.org/projects/hand/ (accessed December 6, 2026)."
    ),
    (
        "EO4GEO, 2021. SAR Data for Flood Mapping: Radar Backscatter, Specular Reflection "
        "and Thresholding. Friedrich-Schiller-Universität Jena Open-Access Remote Sensing "
        "Lecture Series, https://eo4geocourses.github.io/FSU-Jena_SAR-Data-for-Flood-Mapping/ "
        "(accessed December 6, 2026)."
    ),
    (
        "ESA (European Space Agency), 2024. Sentinel-1 SAR Mission and C-Band Instrument "
        "Technical Overview. Copernicus SentiWiki Official Documentation, "
        "https://sentiwiki.copernicus.eu/web/s1-mission (accessed December 6, 2026)."
    ),
    (
        "Hawker, L., Neal, J., Savage, J., Kirkpatrick, T., Lord, R., Zylberberg, Y., "
        "Groeger, A., Thuy, T.D., Fox, S., Agyemang, F., Nam, P.K., 2024. Assessing "
        "LISFLOOD-FP with the next-generation digital elevation model FABDEM using household "
        "survey and remote sensing data in the Central Highlands of Vietnam. Natural Hazards "
        "and Earth System Sciences, 24(2), 539–566. "
        "https://doi.org/10.5194/nhess-24-539-2024."
    ),
    (
        "Hersbach, H., Bell, B., Berrisford, P., Hirahara, S., Horányi, A., Muñoz-Sabater, J., "
        "Nicolas, J., Peubey, C., Radu, R., Schepers, D., Simmons, A., Soci, C., Abdalla, S., "
        "Abellan, X., Balsamo, G., Bechtold, P., Biavati, G., Bidlot, J., Bonavita, M., "
        "De Chiara, G., Dahlgren, P., Dee, D., Diamantakis, M., Dragani, R., Flemming, J., "
        "Forbes, R., Fuentes, M., Geer, A., Haimberger, L., Healy, S., Hogan, R.J., Hólm, E., "
        "Janisková, M., Keeley, S., Laloyaux, P., Lopez, P., Lupu, C., Radnoti, G., de Rosnay, P., "
        "Rozum, I., Vamborg, F., Villaume, S., Thépaut, J.-N., 2020. The ERA5 global reanalysis. "
        "Quarterly Journal of the Royal Meteorological Society, 146(730), 1999–2049. "
        "https://doi.org/10.1002/qj.3803."
    ),
    (
        "Le, D.H., Hoang, T.S., Tong, P.T., Bui, A.T., Vu, H.D., Nguyen, T.H.Y., Trinh, V.N., "
        "2022. Application of remote sensing, RTK, and GIS technology to establish flood "
        "inundation maps for Tuy Hoa Plain, Phu Yen Province. Vietnam Journal of "
        "Hydrometeorology, 740, 36–45 (in Vietnamese with English abstract). "
        "https://doi.org/10.36335/VNJHM.2022(740).36-45."
    ),
    (
        "Linke, S., Lehner, B., Ouellet Dallaire, C., Ariwi, J., Grill, G., Anand, M., "
        "Beames, P., Burchard-Levine, V., Maxwell, S., Moidu, H., Tan, F.F., Thieme, M., "
        "2019. Global hydro-environmental sub-basin and river reach characteristics at high "
        "spatial resolution. Scientific Data, 6(1), 283. "
        "https://doi.org/10.1038/s41597-019-0300-6."
    ),
    (
        "Luong, H.D., Le, Q.H., Phan, V.T., Van, T.H., Tran, T.T., Nguyen, V.D., 2024. "
        "Application of HEC-RAS model for flood inundation simulation in the lower Ba River. "
        "Journal of Climate Change Science, 30, 65–76 (in Vietnamese with English abstract). "
        "https://doi.org/10.55659/2525-2496/30.99719."
    ),
    (
        "Luu, T.D.C., Duong, D.N., Trinh, D.L., Bui, D.Q., 2021. Study on flood hazard "
        "mapping using historical flood marks and digital elevation model. Journal of Science "
        "and Technology in Civil Engineering, 15(3V), 152–164 (in Vietnamese with English "
        "abstract). https://doi.org/10.31814/stce.nuce2021-15(3V)-13."
    ),
    (
        "NDPSC (National Steering Committee for Natural Disaster Prevention and Control), "
        "2022. Characteristics of Natural Disasters in Vietnam in 2021. Vietnam Disaster "
        "Management Authority, Ministry of Agriculture and Rural Development, Hanoi, 260 pp. "
        "(in Vietnamese), https://chinhsach.dmptc.gov.vn/Uploads/Thu%20vien%20tai%20lieu/"
        "Tai%20lieu%20truyen%20thong/Thien%20tai%20Viet%20Nam%202021%20fix%203.pdf "
        "(accessed December 6, 2026)."
    ),
    (
        "Nguyen, Q.B., 2018. Flood mapping based on Sentinel-1 remote sensing imagery and "
        "SRTM digital elevation model for Binh Dinh Province. The University of Danang – "
        "Journal of Science and Technology, 5(126.1), 1–5 (in Vietnamese with English "
        "abstract), https://jst-ud.vn/jst-ud/article/view/460/460 (accessed December 6, 2026)."
    ),
    (
        "Nguyen, B.T., Dang, D.D., Tran, N.A., Tran, T.T., 2021. Flood inundation simulation "
        "in the Ky Lo River area, Phu Yen Province under climate change and sea level rise "
        "impacts. VNU Journal of Science: Earth and Environmental Sciences, 37(4), 80–89 "
        "(in Vietnamese with English abstract). https://doi.org/10.25073/2588-1094/vnuees.4695."
    ),
    (
        "Nguyen, M., Wilson, M.D., Lane, E.M., Brasington, J., Pearson, R.A., 2026. "
        "Quantifying uncertainty in flood predictions due to river bathymetry estimation. "
        "Hydrology and Earth System Sciences, 30(1), 183–203. "
        "https://doi.org/10.5194/hess-30-183-2026."
    ),
    (
        "Nguyen, T.M.T., Trinh, D.L., Trinh, C.T., Do, A.D., 2023. Application of MIKE FLOOD "
        "model for flood mapping considering land cover changes in the Nhat Le River Basin. "
        "Journal of Science and Technology in Civil Engineering, 17(3V), 138–151 (in Vietnamese "
        "with English abstract). https://doi.org/10.31814/stce.huce2023-17(3V)-11."
    ),
    (
        "Pekel, J.-F., Cottam, A., Gorelick, N., Belward, A.S., 2016. High-resolution "
        "mapping of global surface water and its long-term changes. Nature, 540(7633), "
        "418–422. https://doi.org/10.1038/nature20584."
    ),
    (
        "Phu Yen PPC (Phu Yen Provincial People's Committee), 2021. Official report on flood "
        "response and damage assessment for the November 26–30, 2021 rain–flood event in Phu "
        "Yen Province (published December 1, 2021). Vietnam Agriculture and Environment "
        "Newspaper, Ministry of Agriculture and Rural Development (in Vietnamese), "
        "https://nongnghiepmoitruong.vn/phu-yen-khan-truong-khac-phuc-hau-qua-mua-lu-d309394.html "
        "(accessed December 6, 2026)."
    ),
    (
        "Prime Minister of Vietnam, 2018. Decision No. 878/QD-TTg dated July 18, 2018 "
        "promulgating the Inter-Reservoir Operation Procedure in the Ba River Basin. "
        "Government Electronic Information Portal, Hanoi, 50 pp. (in Vietnamese), "
        "https://datafiles.chinhphu.vn/cpp/files/vbpq/2018/07/878-qd-ttg.signed.pdf "
        "(accessed December 6, 2026)."
    ),
    (
        "QGIS Development Team, 2025. QGIS Geographic Information System, Version 3.44. "
        "Open Source Geospatial Foundation (OSGeo), https://www.qgis.org/ "
        "(accessed December 6, 2026)."
    ),
    (
        "Vo, Q.T., Dang, H.K., Huynh, T.K.N., Nguyen, T.H., 2018. Developing a flood "
        "monitoring algorithm for the Mekong Delta based on the Google Earth Engine platform. "
        "Can Tho University Journal of Science, 54(9A), 29–36 (in Vietnamese with English "
        "abstract). https://doi.org/10.22144/ctu.jvn.2018.157."
    ),
    (
        "Zanaga, D., Van De Kerchove, R., Daems, D., De Keersmaecker, W., Brockmann, C., "
        "Kirches, G., Wevers, J., Cartus, O., Santoro, M., Fritz, S., Lesiv, M., Herold, M., "
        "Tsendbazar, N.-E., Xu, P., Ramoino, F., Arino, O., 2022. ESA WorldCover 10 m 2021 "
        "v200. Zenodo Open-Access Repository, https://doi.org/10.5281/zenodo.7254221 "
        "(accessed December 6, 2026)."
    ),
]

# Required in-text author-year tokens mapped 1-to-1 to the 25 References above (for automated parity audit)
REFERENCE_CITE_KEYS = [
    "Bosserelle et al., 2021",
    "Copernicus Programme, 2022",
    "Cucchi et al., 2020",
    "Delestre et al., 2013",
    "Deltares, 2024",
    "Donchyts et al., 2016",
    "EO4GEO, 2021",
    "ESA, 2024",
    "Hawker et al., 2024",
    "Hersbach et al., 2020",
    "Le et al., 2022",
    "Linke et al., 2019",
    "Luong et al., 2024",
    "Luu et al., 2021",
    "NDPSC, 2022",
    "Nguyen, 2018",
    "Nguyen et al., 2021",
    "Nguyen et al., 2026",
    "Nguyen et al., 2023",
    "Pekel et al., 2016",
    "Phu Yen PPC, 2021",
    "Prime Minister of Vietnam, 2018",
    "QGIS Development Team, 2025",
    "Vo et al., 2018",
    "Zanaga et al., 2022",
]

# ==================== TABLES (NO VERTICAL RULES, PLACED AT END PER VJES GUIDELINES) ====================
TABLES = [
    {
        "num": 1,
        "title": "Summary of open-access geospatial, hydrometeorological, and validation datasets harmonized onto the 30\u00a0m Master Grid (UTM Zone 49N, EPSG:32649).",
        "widths": (550, 2100, 3850, 2550),
        "center_cols": {0},
        "rows": [
            ["No.", "Dataset category", "Source and reference", "Native → harmonized resolution"],
            ["1", "Digital Elevation Model", "Copernicus DEM GLO-30, EGM2008 (Copernicus Programme, 2022)", "1″ (~30\u00a0m) → 30\u00a0m raster (.asc)"],
            ["2", "Terrain drainage height", "30\u00a0m D8 HAND derived from Copernicus DEM (500-cell threshold; Donchyts et al., 2016)", "30\u00a0m → 30\u00a0m raster (0–614.27\u00a0m)"],
            ["3", "Land cover & water fraction", "ESA WorldCover 2021 v200 (Zanaga et al., 2022)", "10\u00a0m → 30\u00a0m mode & WF [0, 1]"],
            ["4", "Roughness & infiltration", "Derived from WorldCover 2021 (Nguyen et al., 2023)", "10\u00a0m → 30\u00a0m Manning *n*, IL, CL"],
            ["5", "River network, waterbody & weir", "HydroRIVERS (Linke et al., 2019); JRC Global Surface Water (≥20% occurrence; Pekel et al., 2016); Dong Cam weir", "Vector/30\u00a0m → 41 B1 reaches, 187 cells"],
            ["6", "Hydrometeorological forcing", "ERA5 Hourly ×2.0 (Cucchi et al., 2020; Hersbach et al., 2020) & 4 river boxes (NDPSC, 2022; Prime Minister of Vietnam, 2018)", "0.25° (1\u00a0h) → m/s & m³/s time series"],
            ["7", "Satellite flood validation", "Sentinel-1A IW GRD/RTC, 05:36\u00a0ICT Nov 30, 2021 (ESA, 2024)", "10\u00a0m → 30\u00a0m mask (Otsu & HAND ≤ 15\u00a0m)"],
            ["8", "Published field benchmarks", "Compiled from Le et al. (2022) (109-pt RTK) & Luong et al. (2024) (20 marks)", "1:10,000 district map & 20 point marks"],
        ],
        "note": "Note: All raster inputs cover 2,100 × 2,100 cells (63 × 63\u00a0km = 3,969\u00a0km²) on WGS 84 / UTM Zone 49N (EGM2008) archived in PhuYen_Flood_BGFlood_2021.gpkg with 0.0\u00a0m round-trip cell-center alignment error.",
    },
    {
        "num": 2,
        "title": "Parameterization of ESA WorldCover 2021 land-cover classes into base Manning roughness (*n*), scaled floodplain roughness, and infiltration parameters (IL, CL) on the 30\u00a0m grid.",
        "widths": (1050, 2250, 1150, 1450, 1700, 1450),
        "center_cols": {0, 2, 3, 4, 5},
        "rows": [
            ["ESA code", "Land-cover class (30\u00a0m mode)", "Domain area (km²)", "Base Manning *n* (s/m¹/³)", "Floodplain *n* ×1.5 (cap 0.150)", "IL (mm) / CL (mm/h)"],
            ["80", "Permanent water bodies", "863.12", "0.0330", "0.0495 (coastal band)", "0 / 0.0"],
            ["60", "Bare / sparse sand & land", "25.30", "0.0330", "0.0495", "0 / 0.0"],
            ["30", "Grassland", "325.10", "0.0385", "0.0578", "15 / 3.0"],
            ["40", "Cropland (rice, upland crops)", "568.62", "0.0720", "0.1080", "10 / 2.0"],
            ["90", "Herbaceous wetland", "0.57", "0.0810", "0.1215", "0 / 0.0"],
            ["20", "Shrubland", "0.06", "0.0900", "0.1350", "20 / 4.5"],
            ["10", "Forest (natural & planted)", "2,093.16", "0.1080", "0.1500", "20 / 4.5"],
            ["50", "Built-up residential & urban", "93.07", "0.1500", "0.1500", "2 / 0.5"],
        ],
        "note": "Note: Domain area sums to 3,969.00\u00a0km² across the 63 × 63\u00a0km computational frame. Floodplain roughness scaling (×1.5, capped at 0.1500\u00a0s/m¹/³, Easting 301.5–323.5\u00a0km) represents unresolved paddy bunds and minor rural embankments (including 339,331 permanent-water cells identically in BASE and CENTRAL). GPU runtime infiltration totaled 66,036.7\u00a0m³ (<0.01% of rainfall) under saturated late-November soil conditions.",
    },
    {
        "num": 3,
        "title": "Geometric sensitivity of river bathymetry excavation across the 41 natural Scope B1 reaches (*W* ≥ 60\u00a0m; length 102.823\u00a0km) and final merged CENTRAL terrain.",
        "widths": (3350, 1450, 1425, 1425, 1400),
        "center_cols": {1, 2, 3, 4},
        "rows": [
            ["Bathymetric geometry metric", "B1 LOW (×0.35–0.50)", "B1 CENTRAL (×1.00)", "B1 HIGH (×1.70–2.00)", "Final CENTRAL (+66 cuts)"],
            ["Modified grid cells (>10⁻⁶\u00a0m)", "18,312", "18,320", "18,326", "18,385"],
            ["Modified planimetric area (km²)", "16.48", "16.49", "16.49", "16.55"],
            ["Total excavated channel volume (×10⁶\u00a0m³)", "3.56", "10.17", "20.34", "10.20"],
            ["Maximum centerline lowering (m)", "0.576", "1.647", "3.294", "1.647"],
            ["Minimum post-carving bed elevation (m)", "−0.377", "−1.147", "−2.794", "−1.147"],
            ["Cells breaching −3.50\u00a0m floor / weir", "0 / 0", "0 / 0", "0 / 0", "0 / 0"],
        ],
        "note": "Note: LOW and HIGH apply method-dependent depth uncertainty multipliers (×0.35/×2.00 for the 37 tidal reaches dominating total volume and max lowering, ×0.40/×1.80 for the 3 non-tidal power-law reaches, and ×0.50/×1.70 for the single Manning reach). Final CENTRAL merges B1 CENTRAL with 66 local bridge/culvert bottleneck-clearing cells (47 clusters, max lowering 0.996\u00a0m) via element-wise max while preserving all 187 Dong Cam weir cells.",
    },
    {
        "num": 4,
        "title": "BG_Flood GPU model configuration and specifications of the four area-discharge river inflow boxes for the November 26–30, 2021 flood (0–105\u00a0h).",
        "widths": (2050, 2250, 1800, 2950),
        "center_cols": {2},
        "rows": [
            ["Component / River inflow box", "UTM 49N coordinates (m) / Parameter", "Grid scale & peak (0–105\u00a0h)", "Hydrological role and boundary setup"],
            ["Domain & GPU mesh", "E: 270–333\u00a0km; N: 1,415–1,478\u00a0km", "2,100 × 2,100; 17,424 blocks", "Δ*x* = Δ*y* = 30\u00a0m; level 0 uniform 16 × 16 blocks (18 × 18 halo); ~14.89 / 16\u00a0GB VRAM"],
            ["Solver & boundary setup", "CFL = 0.5; *z*~s,init~ = 1.0\u00a0m; minmask = −4.0\u00a0m", "35 frames (3–105\u00a0h)", "West = Type 0 (closed wall); East/North/South = Type 2 (open outflow)"],
            ["(1) Song Ba Ha (Ba mainstem)", "E: 270,030–270,630; N: 1,441,000–1,443,000", "1,496 cells (1.35\u00a0km²); 6,857.14\u00a0m³/s", "*z*~min~ = 102.0\u00a0m; 5,000\u00a0m³/s at 102\u00a0h; 553.06 × 10⁶\u00a0m³ (32.3% of river volume)"],
            ["(2) Southwest – Song Hinh Res.", "E: 276,000–277,000; N: 1,424,500–1,425,500", "1,225 cells (1.10\u00a0km²); 4,007.14\u00a0m³/s", "82.4% lake at 208.0\u00a0m; peak at 15\u00a0h; 814.37 × 10⁶\u00a0m³ (47.6%); routes via Hinh–Ba"],
            ["(3) Ky Lo River (Phu Giang)", "E: 289,000–290,000; N: 1,476,500–1,477,500", "1,190 cells (1.07\u00a0km²); 1,192.31\u00a0m³/s", "*z*~min~ = 9.0\u00a0m; 500\u00a0m south of north border; 200.22 × 10⁶\u00a0m³ (11.7%)"],
            ["(4) Tuy An – Lower Ky Lo trib.", "E: 301,000–302,000; N: 1,473,500–1,474,500", "1,190 cells (1.07\u00a0km²); 875.00\u00a0m³/s", "*z*~min~ = 4.1\u00a0m; 4.5\u00a0km upstream of Ngan Son bifurcation; 143.24 × 10⁶\u00a0m³ (8.4%)"],
            ["Rainfall forcing (ERA5 ×2.0)", "Uniform domain-wide hourly input", "Max 8.51\u00a0mm/h (79\u00a0h)", "Cumulative 344.71\u00a0mm (0–105\u00a0h); total 4-river inflow = 1,710.88 × 10⁶\u00a0m³"],
        ],
        "note": "Note: All four river boxes inject vertical discharge *Q*(*t*)/*A*~box~ with zero horizontal velocity following Bosserelle et al. (2021) and lie upstream of the five-district coastal plain.",
    },
    {
        "num": 5,
        "title": "Synthetic 8,192-cell benchmark channel verification results at *t* = 3,600\u00a0s comparing cross-sectional carving profiles and transverse weir protection against the same-solver reference bathymetry (REF).",
        "widths": (3050, 1600, 1550, 1450, 1400),
        "center_cols": {1, 2, 3, 4},
        "rows": [
            ["Synthetic benchmark test case", "Excavated volume (m³)", "Depth RMSE at 3,600\u00a0s (m)", "Temporal max RMSE (m)", "Inundation IoU (*h* > 0.3\u00a0m)"],
            ["Uniform 2.0\u00a0m flat-box excavation", "1,785,600", "0.1750", "0.1900", "0.6000"],
            ["Equal-volume flat-bottom (992 cells)", "901,295", "0.1753", "0.1900", "0.6000"],
            ["Equal-volume raised-cosine (992 cells)", "901,295", "0.0801 (−54.33%)", "0.0807", "0.7500"],
            ["24-cell transverse weir: unprotected", "901,295", "0.1878", "0.1769", "0.5042"],
            ["24-cell transverse weir: locked (δ*z* = 0)", "886,758", "0.0746 (−60.28%)", "0.0697", "0.8469"],
        ],
        "note": "Note: Percentage reductions compare equal-volume raised-cosine carving against equal-volume flat-bottom excavation (−54.33%) and locked versus unprotected 24-cell transverse weir (−60.28%). Reference solutions use the identical BG_Flood SWE solver on the prescribed natural channel/weir bathymetry.",
    },
    {
        "num": 6,
        "title": "Spatiotemporal evolution of inundated land area, water volume on land, and in-channel hydrodynamic characteristics (CENTRAL) across nine milestone frames (3–105\u00a0h).",
        "widths": (1850, 1450, 1450, 1500, 1400, 1400),
        "center_cols": {1, 2, 3, 4, 5},
        "rows": [
            ["Frame (elapsed time)", "Inundated land *h* > 0.3\u00a0m (km²)", "Deep flood *h* > 1.0\u00a0m (km²)", "Water volume on land (×10⁶\u00a0m³)", "Mean channel |*U*| (m/s)", "Mean channel *q* (m²/s)"],
            ["Frame 1 (3\u00a0h)", "16.17", "8.05", "18.13", "0.001", "0.001"],
            ["Frame 5 (15\u00a0h)", "52.29", "40.42", "120.31", "0.195", "0.476"],
            ["Frame 10 (30\u00a0h)", "196.64", "90.00", "355.65", "0.723", "3.558"],
            ["Frame 16 (48\u00a0h)", "399.47", "187.42", "683.42", "0.810", "4.657"],
            ["Frame 22 (66\u00a0h)", "462.65", "235.78", "857.87", "0.827", "4.819"],
            ["Frame 28 (84\u00a0h)", "514.75", "281.94", "1,042.10", "0.889", "5.452"],
            ["Frame 32 (96\u00a0h)", "524.06", "299.38", "1,118.97", "0.892", "5.465"],
            ["Frame 34 (102\u00a0h)", "532.45", "307.87", "1,173.18", "0.999", "6.735"],
            ["Frame 35 (105\u00a0h)", "540.14", "315.52", "1,226.27", "1.100", "8.231"],
        ],
        "note": "Note: Elapsed time is measured from 00:00\u00a0ICT (UTC+7) on November 26, 2021. Mean channel |*U*| and *q* = *h*·|*U*| are averaged across the 17,373 carved channel cells (|Δ*z*| > 1\u00a0cm). Frame 34 (102\u00a0h = 06:00\u00a0ICT on November 30, 2021) is synchronized within 24\u00a0min of the Sentinel-1A SAR acquisition (05:36\u00a0ICT).",
    },
    {
        "num": 7,
        "title": "Hydrodynamic flow-regime partitioning and six-class land flood-depth breakdown at *t* = 102\u00a0h comparing BASE and CENTRAL.",
        "widths": (2650, 1100, 1150, 1150, 1150, 1850),
        "center_cols": {1, 2, 3, 4, 5},
        "part_b_left_cols": {5},
        "rows": [
            ["Flow regime / Flood-depth class (*t* = 102\u00a0h)", "Area BASE (km²)", "Area CENTRAL (km²)", "Mean depth CENTRAL (m)", "Median / P95 |*U*| (m/s)", "Mean *q* BASE / CENTRAL (m²/s)"],
            ["Part A: Hydrodynamic flow regimes", "", "", "", "", ""],
            ["Excavated channels (|Δ*z*| > 1\u00a0cm, 17,373 cells)", "15.64", "15.64", "5.231", "0.895 / 2.903", "6.175 / 6.735 (+9.07%)"],
            ["Low-lying floodplain (*z*~b~ < 25\u00a0m)", "312.31", "307.68", "2.473", "0.026 / 0.792", "0.453 / 0.451 (−0.44%)"],
            ["Upland hillslopes (*z*~b~ ≥ 25\u00a0m)", "225.13", "224.77", "1.668", "0.768 / 5.470", "1.788 / 1.784 (−0.22%)"],
            ["All flooded land (WF ≤ 0.5, *h* > 0.3\u00a0m)", "537.44", "532.45", "2.133", "0.057 / 3.810", "1.017 / 1.014 (−0.30%)"],
            ["Part B: Six-class land flood-depth distribution", "", "", "CENTRAL share (%)", "Diff. CENTRAL − BASE (km²)", "Typical geomorphic setting"],
            ["0.3–0.5\u00a0m", "88.16", "88.68", "16.65%", "+0.52", "Footslope transitions & urban margins"],
            ["0.5–1.0\u00a0m", "138.01", "135.90", "25.52%", "−2.11", "Upper terraces & roadside settlements"],
            ["1.0–2.0\u00a0m", "128.31", "126.71", "23.80%", "−1.60", "Tuy Hoa, Phu Hoa, Tay Hoa, Dong Hoa fields"],
            ["2.0–3.0\u00a0m", "69.92", "69.24", "13.00%", "−0.68", "Low-lying Ba & Ban Thach floodplains"],
            ["3.0–5.0\u00a0m", "64.42", "63.67", "11.96%", "−0.75", "Floodplain depressions & lower Ky Lo"],
            ["> 5.0\u00a0m", "48.62", "48.26", "9.06%", "−0.36", "Confined upstream valleys & near-bank"],
        ],
        "note": "Note: P95 denotes the 95th percentile of flow speed |*U*|. In Part A, 92.8% of total overbank reduction (−4.63 of −4.99\u00a0km²) occurs on the low-lying floodplain (*z*~b~ < 25\u00a0m). In Part B, total land inundation (*h* > 0.3\u00a0m) sums to 537.44\u00a0km² (BASE) and 532.45\u00a0km² (CENTRAL, −4.99\u00a0km²).",
    },
    {
        "num": 8,
        "title": "Two-track validation of BASE and CENTRAL at *t* = 102\u00a0h against author-processed Sentinel-1A SAR (before and after HAND filtering) and published field benchmarks (Le et al., 2022; Luong et al., 2024).",
        "widths": (2950, 1950, 2075, 2075),
        "center_cols": {1, 2, 3},
        "rows": [
            ["Validation track / benchmark metric", "Reference observation", "BG_Flood BASE (102\u00a0h)", "BG_Flood CENTRAL (102\u00a0h)"],
            ["Track 1 (Part A): Author-processed Sentinel-1A SAR contingency (05:36\u00a0ICT Nov 30, 2021; 2,563.43\u00a0km²)", "", "", ""],
            ["Raw Otsu (HAND ≥ 0\u00a0m): TP / FP / FN (km²)", "516.84 / 0.00 removed", "283.17 / 217.72 / 233.67", "280.33 / 215.59 / 236.51"],
            ["Raw Otsu (HAND ≥ 0\u00a0m): CSI / F1 (%)", "—", "38.55 / 55.65", "38.27 / 55.36"],
            ["Raw Otsu (HAND ≥ 0\u00a0m): Precision / Recall (%)", "—", "56.53 / 54.79", "56.53 / 54.24"],
            ["HAND ≤ 50\u00a0m (full swath): CSI / F1 / Recall (%)", "454.78 / 62.06 (12.01%) rem.", "40.98 / 58.13 / 61.08", "40.69 / 57.84 / 60.46"],
            ["HAND ≤ 15\u00a0m (full swath): CSI / F1 / Recall (%)", "411.30 / 105.54 (20.42%) rem.", "42.93 / 60.07 / 66.62", "42.63 / 59.78 / 65.92"],
            ["HAND ≤ 15\u00a0m (zone 1,301.38\u00a0km²): CSI / F1 (%)", "91.28% removed confirmed dry", "47.79 / 64.68", "47.48 / 64.38"],
            ["HAND ≤ 15\u00a0m (zone 1,301.38\u00a0km²): Prec. / Rec. (%)", "96.34 of 105.54\u00a0km² dry in both", "62.85 / 66.62", "62.91 / 65.92"],
            ["Track 2 (Part B): Tuy Hoa Plain extent vs. published 109-point GPS/RTK map (Le et al., 2022)", "", "", ""],
            ["Tay Hoa District (Rank 1)", "127.04\u00a0km²", "112.80\u00a0km²", "110.24\u00a0km² (−2.56)"],
            ["Dong Hoa Town (Rank 2)", "89.38\u00a0km²", "70.01\u00a0km²", "69.51\u00a0km² (−0.49)"],
            ["Phu Hoa District (Rank 3)", "66.72\u00a0km²", "57.10\u00a0km²", "55.53\u00a0km² (−1.56)"],
            ["Tuy Hoa City (Rank 4)", "27.08\u00a0km²", "35.68\u00a0km²", "35.64\u00a0km² (−0.04)"],
            ["Four-district total", "310.22\u00a0km² (peak, *h* > 0\u00a0m)", "275.58\u00a0km² (88.8%)", "270.93\u00a0km² (87.3%, −4.65)"],
            ["Track 2 (Part C): Water surface elevation η vs. 20 published flood marks (Luong et al., 2024)", "", "", ""],
            ["All 20 marks (17 unique; *R* / MAE / RMSE)", "*Z*~obs~: 17.60 to 4.08\u00a0m", "0.8587 / 2.69\u00a0m / 2.90\u00a0m", "0.8583 / 2.70\u00a0m / 2.92\u00a0m"],
            ["19 floodplain marks (16 unique; *R* / MAE / RMSE)", "Excl. coastal Point 20", "0.9838 / 2.50\u00a0m / 2.61\u00a0m", "0.9836 / 2.52\u00a0m / 2.63\u00a0m"],
            ["19-mark mean bias / main-channel Δη", "102\u00a0h vs. peak marks", "Bias = −2.50\u00a0m", "Bias = −2.52\u00a0m (−3 to −14\u00a0cm)"],
        ],
        "note": "Note: Under Track 1 raw Otsu, conditional 95% block-bootstrap CI for ΔCSI (CENTRAL − BASE) spans [−0.41%, −0.16%] across 318 spatial blocks (1,000 resamples); filtering with HAND ≤ 15\u00a0m yields comparable lowland Precision between CENTRAL (62.91%) and BASE (62.85%). In Part B, parenthetical km² differences show CENTRAL − BASE computed from exact 30\u00a0m cell counts prior to rounding. In Part C, simulated η is extracted as the wet-cell (*h* > 0.1\u00a0m) median inside a 31 × 31 cell (±450\u00a0m) window around each 0.01°-rounded coordinate in Luong et al. (2024); across 15 × 15 to 41 × 41 windows on the 19 floodplain marks, CENTRAL maintains *R* = 0.983–0.986.",
    },
    {
        "num": 9,
        "title": "Domain-wide composite hydrodynamic flood hazard zoning (*h* and unit discharge *q* = *h*·|*U*|) and exposed built-up and cropland areas at *t* = 102\u00a0h (CENTRAL, WF ≤ 0.5, *h* > 0.3\u00a0m).",
        "widths": (1850, 2500, 1450, 1100, 1150, 1000),
        "center_cols": {2, 3, 4},
        "rows": [
            ["Composite hazard level", "Hydraulic criterion (*h* and *q*)", "Flooded land (km²)", "Domain share (%)", "Built-up exposed (ha)", "Cropland exposed (ha)"],
            ["Level 1 – Low", "0.3 < *h* ≤ 0.5\u00a0m and *q* ≤ 0.5\u00a0m²/s", "61.85", "11.62%", "337.6", "3,036.1"],
            ["Level 2 – Moderate", "0.5 < *h* ≤ 1.0\u00a0m or 0.5 < *q* ≤ 1.0\u00a0m²/s", "117.53", "22.07%", "378.4", "5,880.3"],
            ["Level 3 – High", "1.0 < *h* ≤ 2.0\u00a0m or 1.0 < *q* ≤ 1.5\u00a0m²/s", "121.29", "22.78%", "235.4", "6,434.1"],
            ["Level 4 – Very High", "*h* > 2.0\u00a0m or *q* > 1.5\u00a0m²/s", "231.78", "43.53%", "280.6", "7,104.0"],
            ["Total (all flooded land)", "*h* > 0.3\u00a0m on land (WF ≤ 0.5)", "532.45", "100.00%", "1,232.1", "22,454.4"],
        ],
        "note": "Note: Combined High and Very High hazard (Levels 3–4) spans 353.07\u00a0km² (66.31% of flooded land), exposing 516.0\u00a0ha of built-up land and 13,538.1\u00a0ha of cropland. Relative to depth-only *h* > 2.0\u00a0m (181.16\u00a0km²), incorporating *q* > 1.5\u00a0m²/s upgrades 50.62\u00a0km² (56,245 cells: 49.78\u00a0km² upland torrents, 0.84\u00a0km² lowland banks; exposing 13.59\u00a0ha built-up and 101.15\u00a0ha cropland) into Level 4.",
    },
]

# ==================== FIGURE CAPTIONS (PLACED SEPARATELY AT END PER VJES GUIDELINES) ====================
FIGURE_CAPTIONS = [
    (
        "Figure 1.",
        "Location and topographic setting of the Phu Yen study area in South-Central Vietnam, "
        "showing the Vietnam location inset, provincial boundaries, digital elevation across Phu Yen "
        "Province (30\u00a0m Copernicus DEM GLO-30 inside the 63 × 63\u00a0km domain merged seamlessly "
        "with MERIT DEM over outer northern and western uplands), the 63 × 63\u00a0km (3,969\u00a0km²) "
        "hydrodynamic computational domain (blue dashed frame), the five-district lower coastal "
        "plain (solid black outline), the 41 natural Scope B1 carved river reaches (*W* ≥ 60\u00a0m), "
        "the locked Dong Cam diversion weir, and the four upstream river inflow locations (1)–(4)."
    ),
    (
        "Figure 2.",
        "Harmonized 30\u00a0m geospatial model input layers clipped to the five-district lower Phu "
        "Yen coastal plain (UTM Zone 49N): (a) Copernicus DEM GLO-30 elevation (m); (b) terrain "
        "slope (°); (c) 30\u00a0m Height Above the Nearest Drainage (HAND) index derived via D8 flow routing (m); and "
        "(d) base Manning's roughness coefficient *n* (s/m¹/³) derived from ESA WorldCover 2021."
    ),
    (
        "Figure 3.",
        "Constrained raised-cosine river bathymetry correction method and synthetic benchmark "
        "verification: (a) raised-cosine transverse weighting function *w*(*s*) compared against "
        "linear V-shaped and flat-bottom excavation profiles; (b) coastal bed-elevation safety "
        "floor clamp at *z*~floor~ = −3.50\u00a0m maintaining a 0.50\u00a0m margin above BG_Flood's "
        "deactivation threshold (minmask = −4.00\u00a0m); (c) representative north-to-south "
        "cross-section across the braided Lower Ba River at Easting 314.1\u00a0km showing "
        "both a shallow northern branch (~0.13\u00a0m lowering) and the main southern thalweg "
        "(maximum lowering 1.65\u00a0m) comparing unmodified BASE Copernicus DEM, CENTRAL "
        "cosine-carved bed, and simulated CENTRAL 102\u00a0h water surface elevation η; and "
        "(d) synthetic 8,192-cell benchmark channel water-depth RMSE and IoU at *t* = 3,600\u00a0s "
        "comparing uniform 2.0\u00a0m flat-box (1.79 × 10^6\u00a0m^3) and equal-volume "
        "(0.90 × 10^6\u00a0m^3) flat-bottom versus raised-cosine carving alongside unprotected "
        "versus 24-cell locked transverse weir tests."
    ),
    (
        "Figure 4.",
        "BG_Flood hydrodynamic model domain and November 26–30, 2021 hydrometeorological "
        "forcings: (a) 63 × 63\u00a0km computational domain showing the Type 0 closed reflective "
        "western boundary, Type 2 open zero-gradient eastern, northern, and southern boundaries, "
        "major hydropower reservoirs and weirs, and the four area-discharge river inflow boxes "
        "(1)–(4) (detailed box coordinates and peak discharges are listed in Table 4); (b) hourly "
        "inflow hydrographs *Q*(*t*) at the four river boxes over 0–105\u00a0h from 00:00\u00a0ICT "
        "on November 26, 2021 (vertical dotted line denotes the Sentinel-1A overpass at 101.6\u00a0h); "
        "and (c) bias-adjusted ERA5 (×2.0) hourly rainfall intensity (bars) and cumulative "
        "precipitation (red curve, reaching 344.71\u00a0mm at 105\u00a0h)."
    ),
    (
        "Figure 5.",
        "Spatial distribution of river-bed lowering and resulting hydraulic impact at *t* = 102\u00a0h "
        "(CENTRAL versus BASE): (a) spatial extent of bed lowering |Δ*z*| (>1\u00a0cm) across lower "
        "Phu Yen; (b) frequency distribution of bed lowering across the 17,373 channel cells "
        "excavated by >1\u00a0cm (mean 0.652\u00a0m, median 0.471\u00a0m, maximum 1.647\u00a0m; "
        "total volume 10.20 × 10⁶\u00a0m³ across all 18,385 modified cells); (c) magnified Tuy Hoa "
        "Plain water-depth difference Δ*h* (CENTRAL − BASE) highlighting deeper in-channel flow and "
        "reduced overbank flooding; and (d) corresponding water-surface elevation difference Δη "
        "(CENTRAL − BASE) showing continuous 10–25\u00a0cm stage drawdown downstream of Dong Cam "
        "weir alongside localized near-estuary stage rise northeast of the Da Dien mouth."
    ),
    (
        "Figure 6.",
        "Comparison of domain-wide flooded land area (WF ≤ 0.5) between BASE and CENTRAL across "
        "seven flood-depth thresholds (*h* > 0.1\u00a0m to >5.0\u00a0m) at *t* = 102\u00a0h: "
        "(a) absolute inundated land area (km²) and (b) overbank inundation reduction "
        "(CENTRAL − BASE in km² and relative percentage), peaking at −5.51\u00a0km² (−1.23%) "
        "for *h* > 0.5\u00a0m and reaching −4.99\u00a0km² (−0.93%) at the primary *h* > 0.3\u00a0m "
        "mapping threshold."
    ),
    (
        "Figure 7.",
        "Spatiotemporal flood wave propagation across lower Phu Yen during November 26–30, "
        "2021 (CENTRAL): (a–f) spatial evolution of flood depth (*h* > 0.3\u00a0m) across six "
        "representative hydrodynamic milestones (15, 30, 39, 57, 84, and 102\u00a0h); (g) continuous "
        "35-frame (3–105\u00a0h) inundated land area curves (WF ≤ 0.5, *h* > 0.3\u00a0m) comparing BASE "
        "and CENTRAL; and (h) inundation area difference (CENTRAL − BASE), reaching −4.99\u00a0km² "
        "at 102\u00a0h and −5.06\u00a0km² at 105\u00a0h."
    ),
    (
        "Figure 8.",
        "Hydrodynamic flow structure and six-class flood depth map across the Tuy Hoa alluvial "
        "plain at *t* = 102\u00a0h (CENTRAL): (a) flow velocity magnitude |*U*| (m/s) overlaid with "
        "primary flow-direction vectors; (b) unit discharge *q* = *h*·|*U*| (m²/s) illustrating the "
        "15-fold conveyance contrast between main river corridors and low-velocity agricultural "
        "floodplains; and (c) six-class flood depth map (0.3–0.5\u00a0m to >5.0\u00a0m) across Tuy "
        "Hoa City, Phu Hoa, Tay Hoa, and Dong Hoa districts."
    ),
    (
        "Figure 9.",
        "Track 1 Sentinel-1A SAR spatial validation (05:36\u00a0ICT November 30, 2021; 2,563.43\u00a0km² "
        "valid swath) before and after 30\u00a0m D8 HAND ≤ 15\u00a0m mountain-shadow filtering: "
        "(a, a') raw Otsu flood mask (−8.83\u00a0dB, 516.84\u00a0km²); (b, b') separation of retained "
        "floodwater (411.30\u00a0km², blue) and removed upland radar shadows (HAND > 15\u00a0m, "
        "105.54\u00a0km², red, 91.28% confirmed dry in both models); and (c, c') CENTRAL (*h* > 0.3\u00a0m) "
        "contingency map against the HAND-filtered SAR mask (CSI = 42.63%, Recall = 65.92% full-swath; "
        "CSI = 47.48%, Precision = 62.91% inside the HAND ≤ 15\u00a0m zone), with bottom panels (a'–c') "
        "magnifying the western foothill–Ba River interface (red dashed extent)."
    ),
    (
        "Figure 10.",
        "Track 2 validation against published November 2021 field benchmarks at *t* = 102\u00a0h: "
        "(a) district-level flood extent comparison across Tay Hoa, Dong Hoa, Phu Hoa, and "
        "Tuy Hoa City against the published 109-point GPS/RTK flood map of Le et al. (2022) (peak "
        "envelope, *h* > 0\u00a0m); and (b) scatter plot of simulated water-surface elevation η "
        "against 20 published Lower Ba River flood-mark records (17 unique coordinates) from Luong "
        "et al. (2024), showing the 1 : 1 line, linear fit across 19 floodplain records / 16 unique "
        "coordinates (*R* = 0.984, mean bias −2.52\u00a0m, RMSE 2.63\u00a0m for CENTRAL), and coastal "
        "dune outlier Point 20."
    ),
    (
        "Figure 11.",
        "Applied flood exposure and composite hazard assessment across the Tuy Hoa alluvial "
        "plain at *t* = 102\u00a0h (CENTRAL): (a) spatial exposure of ESA WorldCover 2021 "
        "built-up settlements and agricultural cropland across moderate (0.3–1.0\u00a0m) and "
        "deep (>1.0\u00a0m) inundation classes; and (b) four-level composite flood hazard "
        "zonation combining flood depth *h* and unit discharge *q* = *h*·|*U*| (Levels 1–4, "
        "criteria and domain totals summarized in Table 9)."
    ),
]
