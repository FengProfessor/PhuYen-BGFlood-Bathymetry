# -*- coding: utf-8 -*-
r"""
Export 100% genuine, native QGIS 3.44 LTR Print Layout maps at 500 DPI (Arial font)
for Vietnam Journal of Earth Sciences (VJES) manuscript submission, and save every
editable QGIS project (.qgz) to `qgis_projects/`:
  - Figure 1.jpg : Full Phu Yen study area (seamless DEM, Vietnam inset, native QGIS legend)
  - Figure 2.jpg : 2x2 harmonized 30 m GIS inputs (Copernicus DEM, Slope, HAND, Manning n)
  - work_figs/fig4a_domain_4rivers.png : 63x63 km computational domain, Type 0/2 boundaries, 4 inflow boxes
  - work_figs/fig5a_bed_lowering_map.png : Spatial distribution of bed lowering (>1 cm) in lower Phu Yen
  - work_figs/fig5cd_zoom_diff_pair.png : Tuy Hoa Plain water-depth diff (Delta h) & stage diff (Delta eta) at 102 h
  - work_figs/fig6abcd_4stages.png : 4-stage flood propagation at 15 h, 48 h, 84 h, 102 h (CENTRAL)
  - Figure 7.jpg : Tuy Hoa Plain hydrodynamic flow structure (|U|, q) & 6-class flood depth at 102 h
  - Figure 8.jpg : 1x3 Sentinel-1A SAR spatial validation (SAR mask, BASE contingency, CENTRAL contingency)
"""
from __future__ import annotations

import os
os.environ["GDAL_PAM_ENABLED"] = "NO"
from pathlib import Path
import sys

from PIL import Image
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtGui import QColor, QFont, QPainter
import qgis.core as qc

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")

OUT_ROOT = Path(os.environ.get("VJES_OUT_ROOT", str(Path(__file__).resolve().parents[1] / "output")))
SUB_DIR = Path(os.environ.get("VJES_FIGURES_DIR", str(OUT_ROOT / "figures")))
WORK_DIR = OUT_ROOT / "work_figs"
WORK_GIS = OUT_ROOT / "work_gis"
QGIS_PROJ_DIR = OUT_ROOT / "qgis_projects"

DATA_HAND = Path(os.environ.get("VJES_DATA_HAND", str(OUT_ROOT / "data_hand")))
DATA_HUONGA = Path(os.environ.get("VJES_DATA_HUONGA", str(OUT_ROOT / "data_huonga")))
QGIS_NORTH_ARROW = Path(os.environ.get("QGIS_NORTH_ARROW", "arrows/NorthArrow_04.svg"))

FONT_FAMILY = "Arial"
DPI_EXPORT = 500

# Extents in EPSG:32649 (UTM Zone 49N)
EXT_FIG1_MAIN = (218000.0, 1400000.0, 362000.0, 1521000.0)   # aspect 144/121 = 1.1901
EXT_FIG4A = (258500.0, 1408000.0, 369500.0, 1485000.0)       # aspect 111/77  = 1.4416
EXT_5DIST_PANEL = (255000.0, 1403500.0, 343640.0, 1481500.0)
EXT_5DIST_TIGHT = (264000.0, 1405500.0, 341500.0, 1482500.0)
EXT_4DIST_SINGLE = (264500.0, 1408500.0, 336000.0, 1463500.0)
EXT_4DIST_PAIR = (264500.0, 1408000.0, 336100.0, 1465000.0)
EXT_4DIST_PAIR_TIGHT = (267000.0, 1407000.0, 338000.0, 1463000.0)
EXT_5DIST_SAR = (271500.0, 1403500.0, 342725.0, 1480500.0)
EXT_5DIST_SAR_TIGHT = (278500.0, 1406500.0, 342500.0, 1483500.0)
EXT_ZOOM_SAR = (284000.0, 1425000.0, 315000.0, 1455000.0)

DEPTH_6_BINS_EN = [
    (0.50, "#DEEBF7", "0.3 – 0.5"),
    (1.00, "#9ECAE1", "0.5 – 1.0"),
    (2.00, "#6BAED6", "1.0 – 2.0"),
    (3.00, "#3182BD", "2.0 – 3.0"),
    (5.00, "#08519C", "3.0 – 5.0"),
    (99.0, "#08306B", "> 5.0"),
]


def make_text_format(size_pt: float, bold: bool = False, italic: bool = False,
                     color: str = "#111111", buffer_mm: float = 0.0, buffer_color: str = "#FFFFFF") -> qc.QgsTextFormat:
    tf = qc.QgsTextFormat()
    f = QFont(FONT_FAMILY, max(5, int(round(size_pt))))
    f.setBold(bold)
    f.setItalic(italic)
    tf.setFont(f)
    tf.setSize(size_pt)
    tf.setSizeUnit(qc.QgsUnitTypes.RenderPoints)
    tf.setColor(QColor(color))
    if buffer_mm > 0:
        buf = qc.QgsTextBufferSettings()
        buf.setEnabled(True)
        buf.setSize(buffer_mm)
        buf.setSizeUnit(qc.QgsUnitTypes.RenderMillimeters)
        buf.setColor(QColor(buffer_color))
        buf.setOpacity(0.90)
        tf.setBuffer(buf)
    return tf


def set_simple_labeling(vlayer: qc.QgsVectorLayer, field_name: str, size_pt: float = 7.0,
                        bold: bool = False, italic: bool = False, color: str = "#222222",
                        buffer_mm: float = 0.35, buffer_color: str = "#FFFFFF", dist_mm: float = 0.8,
                        over_point: bool = False):
    pal = qc.QgsPalLayerSettings()
    pal.fieldName = field_name
    pal.enabled = True
    if vlayer.geometryType() == qc.QgsWkbTypes.PointGeometry:
        if over_point:
            pal.placement = qc.Qgis.LabelPlacement.OverPoint if hasattr(qc.Qgis, "LabelPlacement") else qc.QgsPalLayerSettings.OverPoint
        else:
            pal.placement = qc.Qgis.LabelPlacement.OrderedPositionsAroundPoint if hasattr(qc.Qgis, "LabelPlacement") else qc.QgsPalLayerSettings.AroundPoint
            pal.dist = dist_mm
    else:
        pal.placement = qc.Qgis.LabelPlacement.Horizontal if hasattr(qc.Qgis, "LabelPlacement") else qc.QgsPalLayerSettings.Horizontal
    pal.setFormat(make_text_format(size_pt, bold=bold, italic=italic, color=color, buffer_mm=buffer_mm, buffer_color=buffer_color))
    vlayer.setLabelsEnabled(True)
    vlayer.setLabeling(qc.QgsVectorLayerSimpleLabeling(pal))


def make_fill_symbol(fill_color: str, outline_color: str, outline_width_mm: float,
                     pen_style=Qt.SolidLine, brush_style=Qt.SolidPattern, alpha: int = 255) -> qc.QgsFillSymbol:
    sym = qc.QgsFillSymbol.createSimple({})
    sl = sym.symbolLayer(0)
    sl.setBrushStyle(brush_style)
    if brush_style != Qt.NoBrush:
        c = QColor(fill_color)
        c.setAlpha(alpha)
        sl.setColor(c)
    sl.setStrokeColor(QColor(outline_color))
    sl.setStrokeWidth(outline_width_mm)
    sl.setStrokeWidthUnit(qc.QgsUnitTypes.RenderMillimeters)
    sl.setStrokeStyle(pen_style)
    sl.setPenJoinStyle(Qt.RoundJoin)
    return sym


def make_line_symbol(color: str, width_mm: float, pen_style=Qt.SolidLine) -> qc.QgsLineSymbol:
    sym = qc.QgsLineSymbol.createSimple({})
    sl = sym.symbolLayer(0)
    sl.setColor(QColor(color))
    sl.setWidth(width_mm)
    sl.setWidthUnit(qc.QgsUnitTypes.RenderMillimeters)
    sl.setPenStyle(pen_style)
    sl.setPenCapStyle(Qt.RoundCap)
    sl.setPenJoinStyle(Qt.RoundJoin)
    return sym


def make_weir_symbol(size_mm: float = 2.5) -> qc.QgsMarkerSymbol:
    return qc.QgsMarkerSymbol.createSimple({
        "name": "triangle",
        "color": "#D95F02",
        "outline_color": "#111111",
        "outline_width": "0.25",
        "size": str(size_mm),
    })


def apply_hillshade_style(rlayer: qc.QgsRasterLayer, opacity: float = 0.42):
    gray = qc.QgsSingleBandGrayRenderer(rlayer.dataProvider(), 1)
    ce = qc.QgsContrastEnhancement(rlayer.dataProvider().dataType(1))
    ce.setMinimumValue(140)
    ce.setMaximumValue(254)
    ce.setContrastEnhancementAlgorithm(qc.QgsContrastEnhancement.StretchToMinimumMaximum)
    gray.setContrastEnhancement(ce)
    rlayer.setRenderer(gray)
    rlayer.setOpacity(opacity)


def apply_dem_hillshade_overlay(rlayer: qc.QgsRasterLayer, opacity: float = 0.24):
    """Subtle Multiply hillshade overlay on top of bright hypsometric DEM without muddying flat/sunlit relief."""
    gray = qc.QgsSingleBandGrayRenderer(rlayer.dataProvider(), 1)
    ce = qc.QgsContrastEnhancement(rlayer.dataProvider().dataType(1))
    ce.setMinimumValue(40)
    ce.setMaximumValue(205)
    ce.setContrastEnhancementAlgorithm(qc.QgsContrastEnhancement.StretchToMinimumMaximum)
    gray.setContrastEnhancement(ce)
    rlayer.setRenderer(gray)
    rlayer.setOpacity(opacity)
    rlayer.setBlendMode(QPainter.CompositionMode_Multiply)


def apply_continuous_dem_ramp(rlayer: qc.QgsRasterLayer, vmin: float, vmax: float,
                              max_lbl: str = "1,449", blend_multiply: bool = False, opacity: float = 1.0):
    """Luminous classic hypsometric terrain palette + native QGIS ColorRampLegendNodeSettings."""
    stops = [
        (0.000, "#1B7F37"),
        (0.040, "#4CB848"),
        (0.120, "#B7E248"),
        (0.240, "#FFE93B"),
        (0.420, "#FF951A"),
        (0.650, "#E84716"),
        (1.000, "#B02012"),
    ]
    fcn = qc.QgsColorRampShader()
    fcn.setColorRampType(qc.QgsColorRampShader.Interpolated)
    fcn.setMinimumValue(vmin)
    fcn.setMaximumValue(vmax)
    items = [
        qc.QgsColorRampShader.ColorRampItem(vmin + pos * (vmax - vmin), QColor(col), f"{int(round(vmin + pos * (vmax - vmin))):,}")
        for pos, col in stops
    ]
    fcn.setColorRampItemList(items)

    # Set explicit gradient source ramp so QGIS renders full brown->orange->yellow->green with High at top
    grad_stops = [qc.QgsGradientStop(pos, QColor(col)) for pos, col in stops[1:-1]]
    src_ramp = qc.QgsGradientColorRamp(QColor(stops[0][1]), QColor(stops[-1][1]), False, grad_stops)
    fcn.setSourceColorRamp(src_ramp)

    ls = qc.QgsColorRampLegendNodeSettings()
    ls.setUseContinuousLegend(True)
    ls.setOrientation(Qt.Vertical)
    ls.setDirection(qc.QgsColorRampLegendNodeSettings.MinimumToMaximum)
    ls.setMinimumLabel("0")
    ls.setMaximumLabel(max_lbl)
    ls.setTextFormat(make_text_format(5.8, color="#111111"))
    fcn.setLegendSettings(ls)

    shader = qc.QgsRasterShader()
    shader.setRasterShaderFunction(fcn)
    rend = qc.QgsSingleBandPseudoColorRenderer(rlayer.dataProvider(), 1, shader)
    rend.setClassificationMin(vmin)
    rend.setClassificationMax(vmax)
    rlayer.setRenderer(rend)
    rlayer.setOpacity(opacity)
    if blend_multiply:
        rlayer.setBlendMode(QPainter.CompositionMode_Multiply)


def apply_discrete_bins(rlayer: qc.QgsRasterLayer, bins: list[tuple[float, str, str]],
                        opacity: float = 0.95, blend_multiply: bool = False):
    fcn = qc.QgsColorRampShader()
    fcn.setColorRampType(qc.QgsColorRampShader.Discrete)
    items = [qc.QgsColorRampShader.ColorRampItem(ub, QColor(col), lbl) for ub, col, lbl in bins]
    fcn.setColorRampItemList(items)
    shader = qc.QgsRasterShader()
    shader.setRasterShaderFunction(fcn)
    rend = qc.QgsSingleBandPseudoColorRenderer(rlayer.dataProvider(), 1, shader)
    rlayer.setRenderer(rend)
    rlayer.setOpacity(opacity)
    if blend_multiply:
        rlayer.setBlendMode(QPainter.CompositionMode_Multiply)


def apply_paletted(rlayer: qc.QgsRasterLayer, classes: list[tuple[int, str, str]],
                   opacity: float = 0.95, blend_multiply: bool = False):
    p_classes = [qc.QgsPalettedRasterRenderer.Class(val, QColor(col), lbl) for val, col, lbl in classes]
    rend = qc.QgsPalettedRasterRenderer(rlayer.dataProvider(), 1, p_classes)
    rlayer.setRenderer(rend)
    rlayer.setOpacity(opacity)
    if blend_multiply:
        rlayer.setBlendMode(QPainter.CompositionMode_Multiply)


def configure_grid(map_item: qc.QgsLayoutItemMap, major_deg: float, minor_deg: float = 0.0,
                   font_pt: float = 6.8, text_color: str = "#222222", with_crosses: bool = False,
                   show_top: bool = True, show_bottom: bool = True, show_left: bool = True, show_right: bool = True):
    lon_only, lat_only, hide = (
        qc.QgsLayoutItemMapGrid.LongitudeOnly,
        qc.QgsLayoutItemMapGrid.LatitudeOnly,
        qc.QgsLayoutItemMapGrid.HideAll,
    )
    # 1. Primary grid = Longitude only (Top & Bottom borders -> zero orphan lat ticks on top/bottom)
    grid = map_item.grid()
    grid.setEnabled(True)
    grid.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:4326"))
    grid.setIntervalX(major_deg)
    grid.setIntervalY(0.0)
    if with_crosses:
        grid.setStyle(qc.QgsLayoutItemMapGrid.Cross)
        grid.setCrossLength(1.8)
        sym = qc.QgsLineSymbol.createSimple({"color": "#9A9A9A", "width": "0.16"})
        grid.setLineSymbol(sym)
    else:
        grid.setStyle(qc.QgsLayoutItemMapGrid.FrameAnnotationsOnly)
    grid.setFrameStyle(qc.QgsLayoutItemMapGrid.ExteriorTicks)
    grid.setFrameWidth(1.2)
    grid.setFramePenSize(0.28)
    grid.setFramePenColor(QColor(text_color))
    grid.setAnnotationEnabled(True)
    grid.setAnnotationFormat(qc.QgsLayoutItemMapGrid.DegreeMinute)
    grid.setAnnotationPrecision(0)
    grid.setAnnotationTextFormat(make_text_format(font_pt, bold=False, color=text_color))
    grid.setAnnotationFrameDistance(0.9)
    grid.setAnnotationDirection(qc.QgsLayoutItemMapGrid.Horizontal, qc.QgsLayoutItemMapGrid.Top)
    grid.setAnnotationDirection(qc.QgsLayoutItemMapGrid.Horizontal, qc.QgsLayoutItemMapGrid.Bottom)
    grid.setAnnotationDisplay(lon_only if show_top else hide, qc.QgsLayoutItemMapGrid.Top)
    grid.setAnnotationDisplay(lon_only if show_bottom else hide, qc.QgsLayoutItemMapGrid.Bottom)
    grid.setAnnotationDisplay(hide, qc.QgsLayoutItemMapGrid.Left)
    grid.setAnnotationDisplay(hide, qc.QgsLayoutItemMapGrid.Right)
    grid.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameTop, show_top)
    grid.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameBottom, show_bottom)
    grid.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameLeft, False)
    grid.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameRight, False)

    # 2. Dedicated Latitude grid (Left & Right borders -> zero orphan lon ticks on sides)
    g_lat = qc.QgsLayoutItemMapGrid("LatGrid", map_item)
    g_lat.setEnabled(True)
    g_lat.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:4326"))
    g_lat.setIntervalX(0.0)
    g_lat.setIntervalY(major_deg)
    g_lat.setStyle(qc.QgsLayoutItemMapGrid.FrameAnnotationsOnly)
    g_lat.setFrameStyle(qc.QgsLayoutItemMapGrid.ExteriorTicks)
    g_lat.setFrameWidth(1.2)
    g_lat.setFramePenSize(0.28)
    g_lat.setFramePenColor(QColor(text_color))
    g_lat.setAnnotationEnabled(True)
    g_lat.setAnnotationFormat(qc.QgsLayoutItemMapGrid.DegreeMinute)
    g_lat.setAnnotationPrecision(0)
    g_lat.setAnnotationTextFormat(make_text_format(font_pt, bold=False, color=text_color))
    g_lat.setAnnotationFrameDistance(0.9)
    g_lat.setAnnotationDirection(qc.QgsLayoutItemMapGrid.Vertical, qc.QgsLayoutItemMapGrid.Left)
    g_lat.setAnnotationDirection(qc.QgsLayoutItemMapGrid.Vertical, qc.QgsLayoutItemMapGrid.Right)
    g_lat.setAnnotationDisplay(hide, qc.QgsLayoutItemMapGrid.Top)
    g_lat.setAnnotationDisplay(hide, qc.QgsLayoutItemMapGrid.Bottom)
    g_lat.setAnnotationDisplay(lat_only if show_left else hide, qc.QgsLayoutItemMapGrid.Left)
    g_lat.setAnnotationDisplay(lat_only if show_right else hide, qc.QgsLayoutItemMapGrid.Right)
    g_lat.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameTop, False)
    g_lat.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameBottom, False)
    g_lat.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameLeft, show_left)
    g_lat.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameRight, show_right)
    map_item.grids().addGrid(g_lat)

    if minor_deg > 0:
        for nm, ix, iy, tb_on, lr_on in [
            ("MinorLon", minor_deg, 0.0, True, False),
            ("MinorLat", 0.0, minor_deg, False, True),
        ]:
            g_min = qc.QgsLayoutItemMapGrid(nm, map_item)
            g_min.setEnabled(True)
            g_min.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:4326"))
            g_min.setIntervalX(ix)
            g_min.setIntervalY(iy)
            g_min.setStyle(qc.QgsLayoutItemMapGrid.FrameAnnotationsOnly)
            g_min.setFrameStyle(qc.QgsLayoutItemMapGrid.ExteriorTicks)
            g_min.setFrameWidth(0.70)
            g_min.setFramePenSize(0.20)
            g_min.setFramePenColor(QColor(text_color))
            g_min.setAnnotationEnabled(False)
            g_min.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameTop, tb_on and show_top)
            g_min.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameBottom, tb_on and show_bottom)
            g_min.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameLeft, lr_on and show_left)
            g_min.setFrameSideFlag(qc.QgsLayoutItemMapGrid.FrameRight, lr_on and show_right)
            map_item.grids().addGrid(g_min)


def add_north_arrow(layout: qc.QgsPrintLayout, x_mm: float, y_mm: float, w_mm: float = 7.5, h_mm: float = 11.2):
    pic = qc.QgsLayoutItemPicture(layout)
    pic.setPicturePath(str(QGIS_NORTH_ARROW))
    pic.setSvgFillColor(QColor("#1A1A1A"))
    pic.setSvgStrokeColor(QColor("#1A1A1A"))
    pic.attemptMove(qc.QgsLayoutPoint(x_mm, y_mm, qc.QgsUnitTypes.LayoutMillimeters))
    pic.attemptResize(qc.QgsLayoutSize(w_mm, h_mm, qc.QgsUnitTypes.LayoutMillimeters))
    pic.setBackgroundEnabled(False)
    pic.setFrameEnabled(False)
    layout.addLayoutItem(pic)
    return pic


def add_scale_bar(layout: qc.QgsPrintLayout, map_item: qc.QgsLayoutItemMap,
                  right_x: float, bottom_y: float, seg_km: float = 10.0, n_segs: int = 2,
                  style: str = "Line Ticks Up", unit_lbl: str = "km", font_pt: float = 6.3,
                  bg_box: bool = True):
    sb = qc.QgsLayoutItemScaleBar(layout)
    sb.setStyle(style)
    sb.setLinkedMap(map_item)
    sb.setUnits(qc.QgsUnitTypes.DistanceKilometers)
    sb.setUnitsPerSegment(seg_km)
    sb.setNumberOfSegments(n_segs)
    sb.setNumberOfSegmentsLeft(0)
    sb.setHeight(1.45 if font_pt >= 6.2 else 1.25)
    sb.setLineWidth(0.22)
    sb.setLabelBarSpace(1.2)
    sb.setUnitLabel(unit_lbl)
    sb.setTextFormat(make_text_format(font_pt, bold=False, color="#111111", buffer_mm=0.30, buffer_color="#FFFFFF"))
    if bg_box:
        sb.setBoxContentSpace(1.0)
        sb.setBackgroundEnabled(True)
        sb.setBackgroundColor(QColor(255, 255, 255, 232))
        sb.setFrameEnabled(True)
        sb.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.18, qc.QgsUnitTypes.LayoutMillimeters))
        sb.setFrameStrokeColor(QColor("#666666"))
    else:
        sb.setBackgroundEnabled(False)
        sb.setFrameEnabled(False)
    sb.update()
    sb.attemptResize(sb.minimumSize())
    sb.setReferencePoint(qc.QgsLayoutItem.LowerRight)
    sb.attemptMove(qc.QgsLayoutPoint(right_x, bottom_y, qc.QgsUnitTypes.LayoutMillimeters))
    layout.addLayoutItem(sb)
    return sb


def add_legend_box(layout: qc.QgsPrintLayout, map_item: qc.QgsLayoutItemMap,
                   legend_specs: list[tuple[qc.QgsMapLayer, str]],
                   x_mm: float, y_mm: float, ref_point=qc.QgsLayoutItem.LowerLeft,
                   title: str = "Legend", font_pt: float = 6.0, ncol: int = 1,
                   sym_w: float = 4.2, sym_h: float = 2.2, bg_color: str = "#FFFFFF",
                   split_layer: bool = False):
    leg = qc.QgsLayoutItemLegend(layout)
    leg.setTitle(title)
    leg.setLinkedMap(map_item)
    leg.setAutoUpdateModel(False)
    leg.setColumnCount(ncol)
    leg.setSplitLayer(split_layer)
    leg.setEqualColumnWidth(False)
    if hasattr(leg, "setTitleAlignment"):
        leg.setTitleAlignment(Qt.AlignLeft)

    root_grp = leg.model().rootGroup()
    root_grp.clear()
    for lyr, mode in legend_specs:
        node = root_grp.addLayer(lyr)
        if mode == "subgroup":
            qc.QgsLegendRenderer.setNodeLegendStyle(node, qc.QgsLegendStyle.Subgroup)
        else:
            qc.QgsLegendRenderer.setNodeLegendStyle(node, qc.QgsLegendStyle.Hidden)
        if isinstance(lyr, qc.QgsRasterLayer):
            orig_nodes = leg.model().layerOriginalLegendNodes(node)
            # Strip auto-generated "Band 1..." heading only when multiple discrete/paletted nodes exist
            if len(orig_nodes) > 1:
                keep_idxs = [i for i, n in enumerate(orig_nodes) if "Band " not in str(n.data(Qt.DisplayRole))]
                if keep_idxs:
                    qc.QgsMapLayerLegendUtils.setLegendNodeOrder(node, keep_idxs)
                    leg.model().refreshLayerLegend(node)

    leg.rstyle(qc.QgsLegendStyle.Group).setMargin(qc.QgsLegendStyle.Top, 0.0)
    if title:
        leg.rstyle(qc.QgsLegendStyle.Title).setTextFormat(make_text_format(font_pt + 1.2, bold=True, color="#111111"))
        leg.rstyle(qc.QgsLegendStyle.Title).setMargin(qc.QgsLegendStyle.Bottom, 0.9)
        leg.rstyle(qc.QgsLegendStyle.Subgroup).setMargin(qc.QgsLegendStyle.Top, 0.8)
    else:
        leg.rstyle(qc.QgsLegendStyle.Title).setMargin(qc.QgsLegendStyle.Bottom, 0.0)
        leg.rstyle(qc.QgsLegendStyle.Subgroup).setMargin(qc.QgsLegendStyle.Top, 0.2)
    leg.rstyle(qc.QgsLegendStyle.Subgroup).setTextFormat(make_text_format(font_pt + 0.2, bold=True, color="#111111"))
    leg.rstyle(qc.QgsLegendStyle.SymbolLabel).setTextFormat(make_text_format(font_pt, bold=False, color="#111111"))
    leg.rstyle(qc.QgsLegendStyle.Subgroup).setMargin(qc.QgsLegendStyle.Bottom, 0.5)
    leg.rstyle(qc.QgsLegendStyle.Symbol).setMargin(qc.QgsLegendStyle.Top, 0.45)

    leg.setSymbolWidth(sym_w)
    leg.setSymbolHeight(sym_h)
    leg.setBoxSpace(1.4)
    leg.setColumnSpace(3.0)
    leg.setBackgroundEnabled(True)
    c_bg = QColor(bg_color)
    c_bg.setAlpha(245)
    leg.setBackgroundColor(c_bg)
    leg.setFrameEnabled(True)
    leg.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.28, qc.QgsUnitTypes.LayoutMillimeters))
    leg.setFrameStrokeColor(QColor("#333333"))
    leg.adjustBoxSize()
    leg.setReferencePoint(ref_point)
    leg.attemptMove(qc.QgsLayoutPoint(x_mm, y_mm, qc.QgsUnitTypes.LayoutMillimeters))
    layout.addLayoutItem(leg)
    return leg


def add_panel_label(layout: qc.QgsPrintLayout, text: str, center_x: float, top_y: float,
                    width_mm: float = 104.0, height_mm: float = 5.5, font_pt: float = 8.4):
    lbl = qc.QgsLayoutItemLabel(layout)
    lbl.setText(text)
    lbl.setTextFormat(make_text_format(font_pt, bold=True, color="#111111"))
    lbl.setHAlign(Qt.AlignHCenter)
    lbl.setVAlign(Qt.AlignVCenter)
    lbl.attemptResize(qc.QgsLayoutSize(width_mm, height_mm, qc.QgsUnitTypes.LayoutMillimeters))
    lbl.setReferencePoint(qc.QgsLayoutItem.UpperMiddle)
    lbl.attemptMove(qc.QgsLayoutPoint(center_x, top_y, qc.QgsUnitTypes.LayoutMillimeters))
    lbl.setBackgroundEnabled(False)
    lbl.setFrameEnabled(False)
    layout.addLayoutItem(lbl)
    return lbl


def add_base_layers(proj: qc.QgsProject, mode: str = "5dist", border_mm: float = 0.38,
                    show_adm2_labels: bool = False, adm2_font_pt: float = 6.5) -> dict:
    # Uniform pale ocean blue across East Sea (opaque clean vector basemap, zero tile watermarks)
    sea = qc.QgsVectorLayer(str(DATA_HAND / "bien_dong_utm.shp"), "East Sea", "ogr")
    sea.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#D2E7F5", "#8AB4D0", 0.15, alpha=255)))
    proj.addMapLayer(sea)

    nb = qc.QgsVectorLayer(str(DATA_HAND / "neighbor_adm1_utm.shp"), "Adjacent Provinces", "ogr")
    nb.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#F2F2EE", "#AFAFAA", 0.20, alpha=255)))
    proj.addMapLayer(nb)

    py_bg = qc.QgsVectorLayer(str(DATA_HAND / "phuyen_adm1_utm.shp"), "Phu Yen Province", "ogr")
    py_bg.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#F2F2EE", "#AFAFAA", 0.20, alpha=255)))
    proj.addMapLayer(py_bg)

    poly_shp = DATA_HUONGA / ("study_poly_4dist_utm.shp" if mode == "4dist" else "study_poly_5dist_utm.shp")
    poly_lbl = "Tuy Hoa Plain (4 districts)" if mode == "4dist" else "Lower Phu Yen (5 districts)"
    poly_bg = qc.QgsVectorLayer(str(poly_shp), "StudyBg", "ogr")
    poly_bg.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#FAFAF8", "#FAFAF8", 0.0)))
    proj.addMapLayer(poly_bg)

    hs_fn = DATA_HUONGA / ("hs_4dist.tif" if mode == "4dist" else "hs_5dist.tif")
    hs = qc.QgsRasterLayer(str(hs_fn), "Hillshade", "gdal")
    apply_hillshade_style(hs, opacity=0.40)
    proj.addMapLayer(hs)

    pw_fn = DATA_HUONGA / ("pw_4dist.tif" if mode == "4dist" else "pw_5dist.tif")
    pw = qc.QgsRasterLayer(str(pw_fn), "Permanent water", "gdal")
    apply_paletted(pw, [(1, "#8BC6EC", "Permanent water")], opacity=0.92)
    proj.addMapLayer(pw)

    adm2_fn = DATA_HUONGA / ("adm2_4dist_utm.shp" if mode == "4dist" else "adm2_5dist_utm.shp")
    adm2 = qc.QgsVectorLayer(str(adm2_fn), "District boundary", "ogr")
    adm2.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#000000", "#666666", 0.15, pen_style=Qt.DashLine, brush_style=Qt.NoBrush)))
    if show_adm2_labels:
        set_simple_labeling(adm2, "ADM2_EN", size_pt=adm2_font_pt, bold=False, color="#222222", buffer_mm=0.35, over_point=False)
    proj.addMapLayer(adm2)

    poly_border = qc.QgsVectorLayer(str(poly_shp), poly_lbl, "ogr")
    poly_border.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#000000", "#1F1F1F", border_mm, brush_style=Qt.NoBrush)))
    proj.addMapLayer(poly_border)

    dc = qc.QgsVectorLayer(str(DATA_HAND / "dongcam_pt_utm.shp"), "Dong Cam weir", "ogr")
    dc.setRenderer(qc.QgsSingleSymbolRenderer(make_weir_symbol(2.5)))
    proj.addMapLayer(dc)

    return {
        "sea": sea, "nb": nb, "py_bg": py_bg, "poly_bg": poly_bg,
        "hs": hs, "pw": pw, "adm2": adm2, "poly_border": poly_border, "dc": dc,
    }


def flatten_white(im: Image.Image) -> Image.Image:
    if im.mode in ("RGBA", "LA") or ("transparency" in im.info):
        rgba = im.convert("RGBA")
        bg = Image.new("RGB", rgba.size, (255, 255, 255))
        bg.paste(rgba, mask=rgba.split()[3])
        return bg
    return im.convert("RGB")


def fit_print_size(im: Image.Image, dpi: int = DPI_EXPORT, max_w_cm: float = 18.0, max_h_cm: float = 23.5) -> Image.Image:
    """Scale exported artwork to VJES A4 print dimensions (<=18.0 x 23.5 cm) at target DPI."""
    max_w_px = int(round(max_w_cm / 2.54 * dpi))
    max_h_px = int(round(max_h_cm / 2.54 * dpi))
    scale = min(max_w_px / im.width, max_h_px / im.height, 1.0)
    if scale < 0.999:
        new_sz = (int(round(im.width * scale)), int(round(im.height * scale)))
        return im.resize(new_sz, Image.Resampling.LANCZOS)
    return im


def export_layout(proj: qc.QgsProject, layout: qc.QgsPrintLayout, out_path: Path,
                  dpi: int = DPI_EXPORT, crop: bool = True, as_jpeg: bool = False,
                  qgz_name: str | None = None):
    proj.layoutManager().addLayout(layout)
    if qgz_name:
        qgz_path = QGIS_PROJ_DIR / qgz_name
        proj.write(str(qgz_path))
        print(f"[QGIS PROJ] Saved {qgz_path.name}")

    tmp_png = out_path.with_suffix(".tmp_qgis.png") if as_jpeg else out_path
    exporter = qc.QgsLayoutExporter(layout)
    settings = qc.QgsLayoutExporter.ImageExportSettings()
    settings.dpi = dpi
    settings.cropToContents = crop
    settings.cropMargins = qc.QgsMargins(1.5, 1.5, 1.5, 1.5)
    res = exporter.exportToImage(str(tmp_png), settings)
    aux = Path(str(tmp_png) + ".aux.xml")
    if aux.exists():
        aux.unlink()
    im_raw = Image.open(tmp_png)
    im = flatten_white(im_raw)
    if as_jpeg:
        im = fit_print_size(im, dpi=dpi)
        im.save(out_path, format="JPEG", quality=95, subsampling=0, dpi=(dpi, dpi))
        tmp_png.unlink(missing_ok=True)
        print(f"[QGIS JPEG {dpi}dpi] {out_path.name}: {im.size}, res={res}")
    else:
        im.save(out_path, format="PNG", dpi=(dpi, dpi))
        print(f"[QGIS PNG  {dpi}dpi] {out_path.name}: {im.size}, res={res}")
    sys.stdout.flush()


# ==============================================================================
# FIGURE 1: STUDY AREA LOCATION & FULL-PROVINCE TOPOGRAPHY (100% NATIVE QGIS)
# ==============================================================================
def build_fig1_study_area(pkg_path: str):
    proj = qc.QgsProject()
    proj.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))

    sea = qc.QgsVectorLayer(str(DATA_HAND / "bien_dong_utm.shp"), "East Sea", "ogr")
    sea.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#D2E7F5", "#8AB4D0", 0.15, alpha=255)))
    proj.addMapLayer(sea)

    nb = qc.QgsVectorLayer(str(DATA_HAND / "neighbor_adm1_utm.shp"), "Adjacent Provinces", "ogr")
    nb.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#F2F2EE", "#AFAFAA", 0.20, alpha=255)))
    proj.addMapLayer(nb)

    # Pale ocean blue underneath Phu Yen DEM so coastal bays (Xuan Dai, Cu Mong) match East Sea
    py_sea_under = qc.QgsVectorLayer(str(DATA_HAND / "phuyen_adm1_utm.shp"), "PhuYenBayFill", "ogr")
    py_sea_under.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#D2E7F5", "#D2E7F5", 0.0, alpha=255)))
    proj.addMapLayer(py_sea_under)

    hs_py = qc.QgsRasterLayer(str(WORK_GIS / "hs_phuyen_full.tif"), "Hillshade", "gdal")
    apply_dem_hillshade_overlay(hs_py, opacity=0.24)
    proj.addMapLayer(hs_py)

    dem_py = qc.QgsRasterLayer(str(WORK_GIS / "dem_phuyen_full.tif"), "Elevation (m)", "gdal")
    apply_continuous_dem_ramp(dem_py, 0.0, 1700.0, max_lbl="1,700", blend_multiply=False, opacity=1.0)
    proj.addMapLayer(dem_py)

    res_up = qc.QgsVectorLayer(str(DATA_HAND / "reservoirs_major_utm.shp"), "Reservoirs", "ogr")
    res_up.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#72B6E4", "#2B6CB0", 0.20, alpha=215)))
    proj.addMapLayer(res_up)

    riv_up = qc.QgsVectorLayer(str(DATA_HAND / "rivers_full_utm.shp"), "River network", "ogr")
    riv_up.setRenderer(qc.QgsSingleSymbolRenderer(make_line_symbol("#3A86C8", 0.22)))
    proj.addMapLayer(riv_up)

    b1_full = qc.QgsVectorLayer(str(DATA_HAND / "b1_41reaches_full_utm.shp"), "41 carved reaches (B1)", "ogr")
    b1_full.setRenderer(qc.QgsSingleSymbolRenderer(make_line_symbol("#0B4F8A", 0.48)))
    proj.addMapLayer(b1_full)

    adm2_all = qc.QgsVectorLayer(str(DATA_HAND / "phuyen_adm2_utm.shp"), "District boundary", "ogr")
    adm2_all.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#000000", "#6E6E6E", 0.15, pen_style=Qt.DotLine, brush_style=Qt.NoBrush)))
    proj.addMapLayer(adm2_all)

    py_bdr = qc.QgsVectorLayer(str(DATA_HAND / "phuyen_adm1_utm.shp"), "Phu Yen Province", "ogr")
    py_bdr.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#000000", "#333333", 0.38, brush_style=Qt.NoBrush)))
    proj.addMapLayer(py_bdr)

    dom_bdr = qc.QgsVectorLayer(str(DATA_HAND / "domain_63km_poly_utm.shp"), "63 × 63 km domain", "ogr")
    dom_bdr.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#000000", "#1B4F72", 0.48, pen_style=Qt.DashLine, brush_style=Qt.NoBrush)))
    proj.addMapLayer(dom_bdr)

    poly_border = qc.QgsVectorLayer(str(DATA_HAND / "study_poly_5dist_utm.shp"), "Lower plain (5 districts)", "ogr")
    poly_border.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#000000", "#1A1A1A", 0.44, brush_style=Qt.NoBrush)))
    proj.addMapLayer(poly_border)

    dc = qc.QgsVectorLayer(str(DATA_HAND / "dongcam_pt_utm.shp"), "Dong Cam weir", "ogr")
    dc.setRenderer(qc.QgsSingleSymbolRenderer(make_weir_symbol(2.5)))
    proj.addMapLayer(dc)

    riv_pts = qc.QgsVectorLayer(str(DATA_HAND / "river_boxes_pt_utm.shp"), "River inflow boxes (1)–(4)", "ogr")
    riv_pts.setRenderer(qc.QgsSingleSymbolRenderer(qc.QgsMarkerSymbol.createSimple({
        "name": "circle", "color": "#C62828", "outline_color": "#FFFFFF", "outline_width": "0.30", "size": "2.5",
    })))
    riv_pts.setLabelsEnabled(False)
    proj.addMapLayer(riv_pts)

    inflow_lbl_pts = qc.QgsVectorLayer("Point?crs=epsg:32649&field=LBL:string", "InflowLbl", "memory")
    pr_il = inflow_lbl_pts.dataProvider()
    for txt, x, y in [
        ("(1) Song Ba Ha", 279600.0, 1442400.0),
        ("(2) Song Hinh", 276500.0, 1420500.0),
        ("(3) Ky Lo", 289500.0, 1480800.0),
        ("(4) Tuy An", 294500.0, 1471200.0),
    ]:
        ft = qc.QgsFeature(inflow_lbl_pts.fields())
        ft.setAttribute("LBL", txt)
        ft.setGeometry(qc.QgsGeometry.fromPointXY(qc.QgsPointXY(x, y)))
        pr_il.addFeature(ft)
    inflow_lbl_pts.updateExtents()
    inflow_lbl_pts.setRenderer(qc.QgsNullSymbolRenderer())
    set_simple_labeling(inflow_lbl_pts, "LBL", size_pt=6.5, bold=True, color="#A50F15", buffer_mm=0.32, buffer_color="#FFFFFF", over_point=True)
    proj.addMapLayer(inflow_lbl_pts)

    ctx_pts = qc.QgsVectorLayer("Point?crs=epsg:32649&field=LBL:string&field=CAT:string", "ContextLbl", "memory")
    pr_c = ctx_pts.dataProvider()
    for txt, cat, x, y in [
        ("Gia Lai", "PROV", 238000.0, 1495000.0),
        ("Dak Lak", "PROV", 262000.0, 1410500.0),
        ("Khanh Hoa", "PROV", 306000.0, 1405000.0),
        ("Binh Dinh", "PROV", 283000.0, 1513500.0),
        ("EAST SEA", "SEA", 345000.0, 1456000.0),
    ]:
        ft = qc.QgsFeature(ctx_pts.fields())
        ft.setAttribute("LBL", txt)
        ft.setAttribute("CAT", cat)
        ft.setGeometry(qc.QgsGeometry.fromPointXY(qc.QgsPointXY(x, y)))
        pr_c.addFeature(ft)
    ctx_pts.updateExtents()
    ctx_pts.setRenderer(qc.QgsNullSymbolRenderer())
    root_ctx = qc.QgsRuleBasedLabeling.Rule(qc.QgsPalLayerSettings())
    for expr, pt_sz, it, col in [
        ("CAT = 'PROV'", 6.6, False, "#555555"),
        ("CAT = 'SEA'", 7.4, True, "#2B5B84"),
    ]:
        pal = qc.QgsPalLayerSettings()
        pal.fieldName = "LBL"
        pal.enabled = True
        pal.placement = qc.Qgis.LabelPlacement.OverPoint if hasattr(qc.Qgis, "LabelPlacement") else qc.QgsPalLayerSettings.OverPoint
        pal.setFormat(make_text_format(pt_sz, bold=False, italic=it, color=col, buffer_mm=0.25, buffer_color="#FFFFFF"))
        r_i = qc.QgsRuleBasedLabeling.Rule(pal)
        r_i.setFilterExpression(expr)
        root_ctx.appendChild(r_i)
    ctx_pts.setLabelsEnabled(True)
    ctx_pts.setLabeling(qc.QgsRuleBasedLabeling(root_ctx))
    proj.addMapLayer(ctx_pts)

    # --- Vietnam Locator Inset (cartographic neutral land, NO purple!) ---
    world_gpkg = os.path.join(pkg_path, "resources", "data", "world_map.gpkg")
    wl = qc.QgsVectorLayer(world_gpkg + "|layername=countries", "World", "ogr")
    wl.setSubsetString("\"ISO_A3\" != 'VNM'")
    wl.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#F0F0EE", "#CCCCCC", 0.14)))
    proj.addMapLayer(wl, False)
    vnm0 = qc.QgsVectorLayer(str(DATA_HAND / "vnm_adm0_wgs84.shp"), "VNM", "ogr")
    vnm0.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#E2E0DA", "#555555", 0.20)))
    proj.addMapLayer(vnm0, False)
    py_in = qc.QgsVectorLayer(str(DATA_HAND / "phuyen_wgs84.shp"), "PYIn", "ogr")
    py_in.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#D62728", "#8B0000", 0.22)))
    proj.addMapLayer(py_in, False)
    isl_dots = qc.QgsVectorLayer(str(DATA_HAND / "islands_dots_wgs84.shp"), "Islands", "ogr")
    isl_dots.setRenderer(qc.QgsSingleSymbolRenderer(qc.QgsMarkerSymbol.createSimple({
        "name": "circle", "color": "#556877", "outline_color": "#556877", "size": "0.50",
    })))
    proj.addMapLayer(isl_dots, False)

    in_src = qc.QgsVectorLayer(str(DATA_HAND / "inset_labels_wgs84.shp"), "InSrc", "ogr")
    in_lbl = qc.QgsVectorLayer("Point?crs=epsg:4326&field=LBL:string", "InLblEn", "memory")
    tr_map = {
        "Hà Nội": "Hanoi",
        "LÀO": "LAOS",
        "CAMPUCHIA": "CAMBODIA",
        "QĐ. Hoàng Sa": "Hoang Sa Islands",
        "QĐ. Trường Sa": "Truong Sa Islands",
    }
    pr_in = in_lbl.dataProvider()
    for ft_s in in_src.getFeatures():
        ft_n = qc.QgsFeature(in_lbl.fields())
        ft_n.setAttribute("LBL", tr_map.get(ft_s["NAME_VI"], ft_s["NAME_VI"]))
        if ft_s["NAME_VI"] == "CAMPUCHIA":
            ft_n.setGeometry(qc.QgsGeometry.fromPointXY(qc.QgsPointXY(104.35, 12.65)))
        else:
            ft_n.setGeometry(ft_s.geometry())
        pr_in.addFeature(ft_n)
    in_lbl.updateExtents()
    in_lbl.setRenderer(qc.QgsNullSymbolRenderer())
    set_simple_labeling(in_lbl, "LBL", size_pt=4.6, color="#333333", buffer_mm=0.28, dist_mm=0.20)
    proj.addMapLayer(in_lbl, False)

    layout = qc.QgsPrintLayout(proj)
    layout.initializeDefaults()
    layout.setName("VJES_Fig1")
    layout.pageCollection().page(0).setPageSize(qc.QgsLayoutSize(204.0, 166.0, qc.QgsUnitTypes.LayoutMillimeters))

    m_main = qc.QgsLayoutItemMap(layout)
    m_main.attemptMove(qc.QgsLayoutPoint(12.0, 8.0, qc.QgsUnitTypes.LayoutMillimeters))
    m_main.attemptResize(qc.QgsLayoutSize(180.0, 151.2, qc.QgsUnitTypes.LayoutMillimeters))
    m_main.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    m_main.setExtent(qc.QgsRectangle(*EXT_FIG1_MAIN))
    m_main.setLayers([
        inflow_lbl_pts, riv_pts, dc, poly_border, dom_bdr, py_bdr, adm2_all,
        b1_full, riv_up, res_up, hs_py, dem_py, py_sea_under, ctx_pts, sea, nb,
    ])
    m_main.setKeepLayerSet(True)
    m_main.setBackgroundColor(QColor("#F2F2EE"))
    m_main.setFrameEnabled(True)
    m_main.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.35, qc.QgsUnitTypes.LayoutMillimeters))
    m_main.setFrameStrokeColor(QColor("#222222"))
    configure_grid(m_main, major_deg=0.25, minor_deg=0.0, font_pt=6.8, text_color="#222222", with_crosses=False)
    layout.addLayoutItem(m_main)

    # Vietnam Locator Inset placed cleanly inside top-right East Sea (NOT overlapping left/top axes)
    m_in = qc.QgsLayoutItemMap(layout)
    m_in.attemptMove(qc.QgsLayoutPoint(153.5, 10.5, qc.QgsUnitTypes.LayoutMillimeters))
    m_in.attemptResize(qc.QgsLayoutSize(36.0, 45.0, qc.QgsUnitTypes.LayoutMillimeters))
    m_in.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:4326"))
    m_in.setExtent(qc.QgsRectangle(101.8, 7.8, 116.5, 24.8))
    m_in.setLayers([in_lbl, py_in, isl_dots, vnm0, wl])
    m_in.setKeepLayerSet(True)
    m_in.setBackgroundColor(QColor("#D2E8F6"))
    m_in.setFrameEnabled(True)
    m_in.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.30, qc.QgsUnitTypes.LayoutMillimeters))
    m_in.setFrameStrokeColor(QColor("#222222"))
    ov = qc.QgsLayoutItemMapOverview("StudyExtent", m_in)
    ov.setLinkedMap(m_main)
    ov.setFrameSymbol(make_fill_symbol("#000000", "#111111", 0.25, brush_style=Qt.NoBrush))
    m_in.overviews().addOverview(ov)
    layout.addLayoutItem(m_in)

    # Genuine native QGIS Legend in quiet lower-left corner inside m_main
    add_legend_box(
        layout, m_main,
        [
            (poly_border, "hidden"),
            (dom_bdr, "hidden"),
            (py_bdr, "hidden"),
            (riv_pts, "hidden"),
            (dc, "hidden"),
            (b1_full, "hidden"),
            (dem_py, "subgroup"),
        ],
        x_mm=14.2, y_mm=157.0, ref_point=qc.QgsLayoutItem.LowerLeft,
        title="Legend", font_pt=6.0, sym_w=4.4, sym_h=2.2,
    )

    add_north_arrow(layout, x_mm=180.5, y_mm=132.5, w_mm=7.8, h_mm=12.0)
    add_scale_bar(layout, m_main, right_x=189.2, bottom_y=156.2, seg_km=5.0, n_segs=4, style="Single Box", unit_lbl="km", font_pt=6.5, bg_box=False)

    export_layout(proj, layout, SUB_DIR / "Figure 1.jpg", dpi=DPI_EXPORT, crop=True, as_jpeg=True, qgz_name="VJES_Fig1_StudyArea.qgz")


# ==============================================================================
# FIGURE 2: FOUR HARMONIZED 30 M GEOSPATIAL INPUTS (500 DPI JPEG)
# ==============================================================================
def build_fig2_four_inputs():
    proj = qc.QgsProject()
    proj.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    ctx = add_base_layers(proj, mode="5dist", border_mm=0.38)

    dem = qc.QgsRasterLayer(str(DATA_HAND / "dem_5dist.tif"), "Elevation (m)", "gdal")
    apply_discrete_bins(dem, [
        (15.0, "#1B8A6B", "< 15"), (50.0, "#74C476", "15 – 50"), (150.0, "#FFF176", "50 – 150"),
        (400.0, "#E68A3E", "150 – 400"), (1500.0, "#8C3214", "> 400"),
    ], opacity=0.90, blend_multiply=True)
    proj.addMapLayer(dem)

    slp = qc.QgsRasterLayer(str(DATA_HAND / "slope_5dist.tif"), "Slope (°)", "gdal")
    apply_discrete_bins(slp, [
        (2.0, "#FFFFCC", "0 – 2"), (5.0, "#C2E699", "2 – 5"), (12.0, "#FECC5C", "5 – 12"),
        (25.0, "#FD8D3C", "12 – 25"), (90.0, "#BD0026", "> 25"),
    ], opacity=0.90, blend_multiply=True)
    proj.addMapLayer(slp)

    hand = qc.QgsRasterLayer(str(DATA_HAND / "hand_5dist.tif"), "HAND (m)", "gdal")
    apply_discrete_bins(hand, [
        (1.0, "#08519C", "0 – 1"), (3.0, "#3182BD", "1 – 3"), (7.0, "#6BAED6", "3 – 7"),
        (15.0, "#BDD7E7", "7 – 15"), (999.0, "#DFDFDA", "> 15"),
    ], opacity=0.90, blend_multiply=True)
    proj.addMapLayer(hand)

    mn = qc.QgsRasterLayer(str(DATA_HAND / "manning_wc_class_5dist.tif"), "Base Manning n (s/m¹/³)", "gdal")
    apply_paletted(mn, [
        (1, "#2B8CBE", "0.033 (Water, bare)"),
        (2, "#A1D99B", "0.0385 (Grassland)"),
        (3, "#FED976", "0.072 (Cropland)"),
        (4, "#FD8D3C", "0.081–0.090 (Wetland/shrub)"),
        (5, "#238443", "0.108 (Forest)"),
        (6, "#CB181D", "0.150 (Built-up)"),
    ], opacity=0.92, blend_multiply=True)
    proj.addMapLayer(mn)

    layout = qc.QgsPrintLayout(proj)
    layout.initializeDefaults()
    layout.setName("VJES_Fig2")
    layout.pageCollection().page(0).setPageSize(qc.QgsLayoutSize(180.0, 196.0, qc.QgsUnitTypes.LayoutMillimeters))

    panels = [
        ("(a) Copernicus DEM GLO-30 elevation", dem, 12.0, 14.5),
        ("(b) Terrain slope", slp, 92.0, 14.5),
        ("(c) 30 m HAND index", hand, 12.0, 101.0),
        ("(d) Base Manning roughness n", mn, 92.0, 101.0),
    ]
    pw_mm, ph_mm = 76.0, 76.0
    last_mp = None
    for idx, (tit, r_lyr, px, py) in enumerate(panels):
        lbl_y = (py - 9.8) if idx in (0, 1) else (py - 6.8)
        add_panel_label(layout, tit, center_x=px + pw_mm / 2.0, top_y=lbl_y, width_mm=pw_mm + 4.0, font_pt=8.4)
        mp = qc.QgsLayoutItemMap(layout)
        mp.attemptMove(qc.QgsLayoutPoint(px, py, qc.QgsUnitTypes.LayoutMillimeters))
        mp.attemptResize(qc.QgsLayoutSize(pw_mm, ph_mm, qc.QgsUnitTypes.LayoutMillimeters))
        mp.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
        mp.setExtent(qc.QgsRectangle(*EXT_5DIST_TIGHT))
        if idx == 2:
            mp.setLayers([ctx["dc"], ctx["poly_border"], ctx["adm2"], ctx["pw"], r_lyr, ctx["hs"], ctx["poly_bg"], ctx["py_bg"], ctx["nb"], ctx["sea"]])
        else:
            mp.setLayers([ctx["dc"], ctx["poly_border"], ctx["adm2"], r_lyr, ctx["hs"], ctx["poly_bg"], ctx["py_bg"], ctx["nb"], ctx["sea"]])
        mp.setKeepLayerSet(True)
        mp.setBackgroundColor(QColor("#F2F2EE"))
        mp.setFrameEnabled(True)
        mp.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.32, qc.QgsUnitTypes.LayoutMillimeters))
        configure_grid(
            mp, major_deg=0.20, minor_deg=0.04, font_pt=7.0, with_crosses=False,
            show_top=(idx in (0, 1)), show_bottom=(idx in (2, 3)),
            show_left=(idx in (0, 2)), show_right=(idx in (1, 3)),
        )
        layout.addLayoutItem(mp)
        add_legend_box(
            layout, mp, [(r_lyr, "subgroup")],
            x_mm=px + 1.8, y_mm=py + ph_mm - 1.8, ref_point=qc.QgsLayoutItem.LowerLeft,
            title="", font_pt=7.0 if idx == 3 else 7.3, sym_w=4.0, sym_h=2.2,
        )
        if idx == 0:
            add_north_arrow(layout, x_mm=px + pw_mm - 8.2, y_mm=py + 2.0, w_mm=6.2, h_mm=9.4)
        if idx == 3:
            add_scale_bar(layout, mp, right_x=px + pw_mm - 1.8, bottom_y=py + ph_mm - 1.8, seg_km=10.0, n_segs=2, font_pt=7.0)
        last_mp = mp

    add_legend_box(
        layout, last_mp,
        [(ctx["poly_border"], "hidden"), (ctx["adm2"], "hidden"), (ctx["dc"], "hidden")],
        x_mm=90.0, y_mm=184.5, ref_point=qc.QgsLayoutItem.UpperMiddle,
        title="", font_pt=7.3, ncol=3, sym_w=4.4, sym_h=2.3,
    )
    export_layout(proj, layout, SUB_DIR / "Figure 2.jpg", dpi=DPI_EXPORT, crop=False, as_jpeg=True, qgz_name="VJES_Fig2_Inputs30m.qgz")


# ==============================================================================
# FIGURE 4a: 63x63 KM DOMAIN, BOUNDARIES & 4 RIVER BOXES (100% NATIVE QGIS)
# ==============================================================================
def build_fig4a_domain():
    proj = qc.QgsProject()
    proj.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))

    # Uniform pale blue ocean across the entire East Sea (opaque solid vector fill, zero tile watermarks)
    sea_bg = qc.QgsVectorLayer(str(DATA_HAND / "bien_dong_utm.shp"), "East Sea", "ogr")
    sea_bg.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#D2E7F5", "#8AB4D0", 0.15, alpha=255)))
    proj.addMapLayer(sea_bg)

    nb = qc.QgsVectorLayer(str(DATA_HAND / "neighbor_adm1_utm.shp"), "Adjacent Provinces", "ogr")
    nb.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#F2F2EE", "#AFAFAA", 0.20, alpha=255)))
    proj.addMapLayer(nb)

    py_bg = qc.QgsVectorLayer(str(DATA_HAND / "phuyen_adm1_utm.shp"), "Phu Yen Bg", "ogr")
    py_bg.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#F2F2EE", "#AFAFAA", 0.20, alpha=255)))
    proj.addMapLayer(py_bg)

    hs_63 = qc.QgsRasterLayer(str(DATA_HAND / "hs_full63_land.tif"), "Hillshade", "gdal")
    apply_dem_hillshade_overlay(hs_63, opacity=0.24)
    proj.addMapLayer(hs_63)

    dem_63 = qc.QgsRasterLayer(str(DATA_HAND / "dem_full63_land.tif"), "Elevation (m)", "gdal")
    apply_continuous_dem_ramp(dem_63, 0.0, 1449.0, max_lbl="1,449", blend_multiply=False, opacity=1.0)
    proj.addMapLayer(dem_63)

    adm2_all = qc.QgsVectorLayer(str(DATA_HAND / "phuyen_adm2_utm.shp"), "District boundary", "ogr")
    adm2_all.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#000000", "#757575", 0.14, pen_style=Qt.DotLine, brush_style=Qt.NoBrush)))
    proj.addMapLayer(adm2_all)

    py_bdr = qc.QgsVectorLayer(str(DATA_HAND / "phuyen_adm1_utm.shp"), "Phu Yen Province", "ogr")
    py_bdr.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#000000", "#555555", 0.34, brush_style=Qt.NoBrush)))
    proj.addMapLayer(py_bdr)

    poly5 = qc.QgsVectorLayer(str(DATA_HAND / "study_poly_5dist_utm.shp"), "Lower plain (5 districts)", "ogr")
    poly5.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#000000", "#1F1F1F", 0.42, pen_style=Qt.DashLine, brush_style=Qt.NoBrush)))
    proj.addMapLayer(poly5)

    rb_63 = qc.QgsVectorLayer(str(DATA_HAND / "riverbanks_full63_utm.shp"), "Reservoirs, lagoon, rivers", "ogr")
    rb_63.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#72B6E4", "#2B6CB0", 0.18, alpha=215)))
    proj.addMapLayer(rb_63)

    res_maj = qc.QgsVectorLayer(str(DATA_HAND / "reservoirs_major_utm.shp"), "Major reservoirs", "ogr")
    res_maj.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#72B6E4", "#2B6CB0", 0.22, alpha=225)))
    proj.addMapLayer(res_maj)

    riv_full = qc.QgsVectorLayer(str(DATA_HAND / "rivers_full_utm.shp"), "River network", "ogr")
    riv_full.setRenderer(qc.QgsSingleSymbolRenderer(make_line_symbol("#3A86C8", 0.22)))
    proj.addMapLayer(riv_full)

    b1_full = qc.QgsVectorLayer(str(DATA_HAND / "b1_41reaches_full_utm.shp"), "41 carved reaches (B1)", "ogr")
    b1_full.setRenderer(qc.QgsSingleSymbolRenderer(make_line_symbol("#0B4F8A", 0.48)))
    proj.addMapLayer(b1_full)

    bnd_open = qc.QgsVectorLayer(str(DATA_HAND / "domain_open_3sides_utm.shp"), "N, E, S: Type 2 (open outflow)", "ogr")
    bnd_open.setRenderer(qc.QgsSingleSymbolRenderer(make_line_symbol("#00695C", 0.62, pen_style=Qt.DashLine)))
    proj.addMapLayer(bnd_open)

    bnd_wall = qc.QgsVectorLayer(str(DATA_HAND / "domain_wall_west_utm.shp"), "West: Type 0 (closed wall)", "ogr")
    bnd_wall.setRenderer(qc.QgsSingleSymbolRenderer(make_line_symbol("#B71C1C", 0.78, pen_style=Qt.SolidLine)))
    proj.addMapLayer(bnd_wall)

    box_poly = qc.QgsVectorLayer(str(DATA_HAND / "river_boxes_poly_utm.shp"), "River inflow boxes (1)–(4)", "ogr")
    box_poly.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#D32F2F", "#7F0000", 0.35, alpha=195)))
    proj.addMapLayer(box_poly)

    structs = qc.QgsVectorLayer(str(DATA_HAND / "key_structures_utm.shp"), "Hydraulic structures", "ogr")
    hpp_sym = qc.QgsMarkerSymbol.createSimple({
        "name": "square", "color": "#1A237E", "outline_color": "#FFFFFF", "outline_width": "0.25", "size": "2.2",
    })
    weir_sym = make_weir_symbol(2.4)
    structs.setRenderer(qc.QgsCategorizedSymbolRenderer("KIND", [
        qc.QgsRendererCategory("HPP", hpp_sym, "Hydropower dams"),
        qc.QgsRendererCategory("WEIR", weir_sym, "Diversion weirs"),
    ]))
    proj.addMapLayer(structs)

    # Restrained, non-redundant native QGIS labels
    geo_pts = qc.QgsVectorLayer("Point?crs=epsg:32649&field=LBL:string&field=CAT:string", "LabelsEn", "memory")
    pr = geo_pts.dataProvider()
    for txt, cat, x, y in [
        ("O Loan Lagoon", "WATER", 321400.0, 1468800.0),
        ("EAST SEA", "SEA", 348500.0, 1438000.0),
        ("Ba River", "RIVER", 293500.0, 1440800.0),
        ("Ban Thach River", "RIVER", 306500.0, 1428800.0),
        ("Tien Chau", "ESTUARY", 323800.0, 1475600.0),
        ("Da Dien", "ESTUARY", 327200.0, 1445200.0),
        ("Da Nong", "ESTUARY", 331200.0, 1430800.0),
        ("Song Ba Ha Dam", "STRUCT", 279600.0, 1439300.0),
        ("Song Hinh Dam", "STRUCT", 287200.0, 1433300.0),
        ("Dong Cam Weir", "STRUCT", 306500.0, 1436800.0),
        ("Tam Giang Weir", "STRUCT", 313200.0, 1474700.0),
        ("Dong Xuan", "DIST", 278200.0, 1463500.0),
        ("Son Hoa", "DIST", 295200.0, 1445600.0),
        ("Phu Hoa", "DIST", 311500.0, 1446800.0),
        ("Tuy Hoa", "DIST", 317200.0, 1449800.0),
        ("Tay Hoa", "DIST", 302000.0, 1433800.0),
        ("Dong Hoa", "DIST", 319800.0, 1435800.0),
        ("Tuy An", "DIST", 311500.0, 1458800.0),
        ("(1) Song Ba Ha", "BOX", 279600.0, 1443600.0),
        ("(2) Song Hinh", "BOX", 275000.0, 1421800.0),
        ("(3) Ky Lo", "BOX", 286200.0, 1473200.0),
        ("(4) Tuy An", "BOX", 297200.0, 1469800.0),
    ]:
        ft = qc.QgsFeature(geo_pts.fields())
        ft.setAttribute("LBL", txt)
        ft.setAttribute("CAT", cat)
        ft.setGeometry(qc.QgsGeometry.fromPointXY(qc.QgsPointXY(x, y)))
        pr.addFeature(ft)
    geo_pts.updateExtents()
    geo_pts.setRenderer(qc.QgsNullSymbolRenderer())

    root_rule = qc.QgsRuleBasedLabeling.Rule(qc.QgsPalLayerSettings())
    for expr, f_pt, is_b, is_it, col, buf_mm, buf_col in [
        ("CAT = 'WATER'", 6.2, True, True, "#15578A", 0.30, "#FFFFFF"),
        ("CAT = 'SEA'", 7.4, True, True, "#2B5B84", 0.30, "#D2E7F5"),
        ("CAT = 'RIVER'", 6.2, True, True, "#0B4F8A", 0.28, "#FFFFFF"),
        ("CAT = 'ESTUARY'", 5.9, False, True, "#004D40", 0.28, "#FFFFFF"),
        ("CAT = 'STRUCT'", 6.0, True, False, "#1A237E", 0.30, "#FFFFFF"),
        ("CAT = 'DIST'", 5.9, False, False, "#3A3A3A", 0.28, "#FFFFFF"),
        ("CAT = 'BOX'", 6.5, True, False, "#9E0B0B", 0.32, "#FFFFFF"),
    ]:
        pal = qc.QgsPalLayerSettings()
        pal.fieldName = "LBL"
        pal.enabled = True
        pal.placement = qc.Qgis.LabelPlacement.OverPoint if hasattr(qc.Qgis, "LabelPlacement") else qc.QgsPalLayerSettings.OverPoint
        pal.priority = 10
        pal.setFormat(make_text_format(f_pt, bold=is_b, italic=is_it, color=col, buffer_mm=buf_mm, buffer_color=buf_col))
        r_item = qc.QgsRuleBasedLabeling.Rule(pal)
        r_item.setFilterExpression(expr)
        root_rule.appendChild(r_item)
    geo_pts.setLabelsEnabled(True)
    geo_pts.setLabeling(qc.QgsRuleBasedLabeling(root_rule))
    proj.addMapLayer(geo_pts)

    layout = qc.QgsPrintLayout(proj)
    layout.initializeDefaults()
    layout.setName("VJES_Fig4a")
    layout.pageCollection().page(0).setPageSize(qc.QgsLayoutSize(214.0, 148.0, qc.QgsUnitTypes.LayoutMillimeters))

    m_main = qc.QgsLayoutItemMap(layout)
    m_main.attemptMove(qc.QgsLayoutPoint(12.0, 8.0, qc.QgsUnitTypes.LayoutMillimeters))
    m_main.attemptResize(qc.QgsLayoutSize(190.0, 131.8, qc.QgsUnitTypes.LayoutMillimeters))
    m_main.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    m_main.setExtent(qc.QgsRectangle(*EXT_FIG4A))
    m_main.setLayers([
        geo_pts, structs, box_poly, bnd_wall, bnd_open,
        poly5, b1_full, riv_full, res_maj, rb_63, py_bdr, adm2_all,
        hs_63, dem_63, py_bg, nb, sea_bg,
    ])
    m_main.setKeepLayerSet(True)
    m_main.setBackgroundColor(QColor("#F2F2EE"))
    m_main.setFrameEnabled(True)
    m_main.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.35, qc.QgsUnitTypes.LayoutMillimeters))
    m_main.setFrameStrokeColor(QColor("#222222"))
    configure_grid(m_main, major_deg=0.20, minor_deg=0.04, font_pt=6.8, text_color="#222222", with_crosses=False)
    layout.addLayoutItem(m_main)

    add_north_arrow(layout, x_mm=191.5, y_mm=10.2, w_mm=7.6, h_mm=11.6)
    add_legend_box(
        layout, m_main,
        [
            (box_poly, "hidden"),
            (bnd_wall, "hidden"),
            (bnd_open, "hidden"),
            (poly5, "hidden"),
            (py_bdr, "hidden"),
            (structs, "hidden"),
            (b1_full, "hidden"),
            (rb_63, "hidden"),
            (dem_63, "subgroup"),
        ],
        x_mm=199.8, y_mm=23.0, ref_point=qc.QgsLayoutItem.UpperRight,
        title="Legend", font_pt=5.8, sym_w=4.2, sym_h=2.1,
    )
    add_scale_bar(layout, m_main, right_x=199.6, bottom_y=137.4, seg_km=5.0, n_segs=4, style="Single Box", unit_lbl="km", font_pt=6.6, bg_box=False)
    export_layout(proj, layout, WORK_DIR / "fig4a_domain_4rivers.png", dpi=DPI_EXPORT, crop=True, as_jpeg=False, qgz_name="VJES_Fig4a_ModelDomain.qgz")


# ==============================================================================
# FIGURE 5a & 5c-d: BED LOWERING MAP + TUY HOA DELTA-H / DELTA-ETA (500 DPI PNG)
# ==============================================================================
def build_fig5_maps():
    proj = qc.QgsProject()
    proj.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    ctx = add_base_layers(proj, mode="5dist", border_mm=0.38)

    bed = qc.QgsRasterLayer(str(DATA_HUONGA / "bed_low_5dist.tif"), "Bed lowering |Δz| (m)", "gdal")
    apply_discrete_bins(bed, [
        (0.25, "#7FCDBB", "0.01 – 0.25"), (0.50, "#41B6C4", "0.25 – 0.50"),
        (1.00, "#1D91C0", "0.50 – 1.00"), (1.40, "#225EA8", "1.00 – 1.40"),
        (2.00, "#0C2C84", "1.40 – 1.65"),
    ], opacity=0.98)
    proj.addMapLayer(bed)
    riv5 = qc.QgsVectorLayer(str(DATA_HUONGA / "rivers_5dist_utm.shp"), "Rivers", "ogr")
    riv5.setRenderer(qc.QgsSingleSymbolRenderer(make_line_symbol("#90CAF9", 0.20)))
    proj.addMapLayer(riv5)

    layout = qc.QgsPrintLayout(proj)
    layout.initializeDefaults()
    layout.setName("VJES_Fig5a")
    layout.pageCollection().page(0).setPageSize(qc.QgsLayoutSize(92.0, 94.0, qc.QgsUnitTypes.LayoutMillimeters))

    add_panel_label(layout, "(a) Spatial bed lowering (> 1 cm)", center_x=48.5, top_y=2.2, width_mm=84.0, font_pt=8.2)
    mp = qc.QgsLayoutItemMap(layout)
    mp.attemptMove(qc.QgsLayoutPoint(11.5, 13.0, qc.QgsUnitTypes.LayoutMillimeters))
    mp.attemptResize(qc.QgsLayoutSize(74.0, 74.0, qc.QgsUnitTypes.LayoutMillimeters))
    mp.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    mp.setExtent(qc.QgsRectangle(*EXT_5DIST_TIGHT))
    mp.setLayers([ctx["dc"], ctx["poly_border"], bed, riv5, ctx["adm2"], ctx["pw"], ctx["hs"], ctx["poly_bg"], ctx["py_bg"], ctx["nb"], ctx["sea"]])
    mp.setKeepLayerSet(True)
    mp.setBackgroundColor(QColor("#F2F2EE"))
    mp.setFrameEnabled(True)
    mp.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.32, qc.QgsUnitTypes.LayoutMillimeters))
    configure_grid(mp, major_deg=0.20, minor_deg=0.04, font_pt=6.8, with_crosses=False,
                   show_top=True, show_bottom=True, show_left=True, show_right=False)
    layout.addLayoutItem(mp)

    add_legend_box(layout, mp, [(ctx["poly_border"], "hidden"), (ctx["dc"], "hidden")],
                   x_mm=13.2, y_mm=14.8, ref_point=qc.QgsLayoutItem.UpperLeft, title="", font_pt=6.4, sym_w=3.8, sym_h=2.0)
    add_legend_box(layout, mp, [(bed, "subgroup")],
                   x_mm=13.2, y_mm=85.2, ref_point=qc.QgsLayoutItem.LowerLeft, title="", font_pt=7.0, sym_w=3.8, sym_h=2.1)
    add_north_arrow(layout, x_mm=11.5 + 74.0 - 7.8, y_mm=14.8, w_mm=5.8, h_mm=8.8)
    add_scale_bar(layout, mp, right_x=11.5 + 74.0 - 1.8, bottom_y=13.0 + 74.0 - 1.8, seg_km=10.0, n_segs=2, font_pt=6.8)
    export_layout(proj, layout, WORK_DIR / "fig5a_bed_lowering_map.png", dpi=DPI_EXPORT, crop=False, as_jpeg=False, qgz_name="VJES_Fig5a_BedLowering.qgz")

    # 5c-d: Magnified Tuy Hoa Plain Delta-h and Delta-eta (1:1 print scale 180x96 mm)
    proj_z = qc.QgsProject()
    proj_z.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    ctx4 = add_base_layers(proj_z, mode="4dist", border_mm=0.38)

    r_dh4 = qc.QgsRasterLayer(str(DATA_HUONGA / "dh_4dist.tif"), "Depth diff. Δh (m)", "gdal")
    apply_discrete_bins(r_dh4, [
        (-0.20, "#B35806", "< −0.20"), (-0.05, "#F1A340", "−0.20 to −0.05"),
        (-0.01, "#FEE0B6", "−0.05 to −0.01"), (0.20, "#92C5DE", "+0.01 to +0.20"),
        (0.60, "#4393C3", "+0.20 to +0.60"), (99.0, "#2166AC", "> +0.60"),
    ], opacity=0.96)
    proj_z.addMapLayer(r_dh4)

    r_dzs4 = qc.QgsRasterLayer(str(DATA_HUONGA / "dzs_4dist.tif"), "Stage diff. Δη (m)", "gdal")
    apply_discrete_bins(r_dzs4, [
        (-0.20, "#084594", "< −0.20"), (-0.10, "#2171B5", "−0.20 to −0.10"),
        (-0.03, "#6BAED6", "−0.10 to −0.03"), (-0.005, "#BDD7E7", "−0.03 to −0.005"),
        (99.0, "#EF6548", "> +0.005"),
    ], opacity=0.96)
    proj_z.addMapLayer(r_dzs4)

    layout_z = qc.QgsPrintLayout(proj_z)
    layout_z.initializeDefaults()
    layout_z.setName("VJES_Fig5cd")
    layout_z.pageCollection().page(0).setPageSize(qc.QgsLayoutSize(180.0, 96.0, qc.QgsUnitTypes.LayoutMillimeters))

    zw_mm, zh_mm = 78.0, 61.0
    last_mp4 = None
    for idx, (tit, r_lyr, px, py) in enumerate([
        ("(c) Water-depth difference Δh (CENTRAL − BASE)", r_dh4, 11.0, 14.5),
        ("(d) Water-surface elevation difference Δη (CENTRAL − BASE)", r_dzs4, 91.0, 14.5),
    ]):
        add_panel_label(layout_z, tit, center_x=px + zw_mm / 2.0, top_y=py - 10.6, width_mm=zw_mm + 4.0, font_pt=7.8)
        mp = qc.QgsLayoutItemMap(layout_z)
        mp.attemptMove(qc.QgsLayoutPoint(px, py, qc.QgsUnitTypes.LayoutMillimeters))
        mp.attemptResize(qc.QgsLayoutSize(zw_mm, zh_mm, qc.QgsUnitTypes.LayoutMillimeters))
        mp.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
        mp.setExtent(qc.QgsRectangle(*EXT_4DIST_PAIR_TIGHT))
        mp.setLayers([ctx4["dc"], ctx4["poly_border"], ctx4["adm2"], r_lyr, ctx4["pw"], ctx4["hs"], ctx4["poly_bg"], ctx4["py_bg"], ctx4["nb"], ctx4["sea"]])
        mp.setKeepLayerSet(True)
        mp.setBackgroundColor(QColor("#F2F2EE"))
        mp.setFrameEnabled(True)
        mp.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.32, qc.QgsUnitTypes.LayoutMillimeters))
        configure_grid(mp, major_deg=0.20, minor_deg=0.04, font_pt=6.8, with_crosses=False,
                       show_top=True, show_bottom=True, show_left=(idx == 0), show_right=(idx == 1))
        layout_z.addLayoutItem(mp)
        if idx == 0:
            add_north_arrow(layout_z, x_mm=px + zw_mm - 8.0, y_mm=py + 2.0, w_mm=6.0, h_mm=9.2)
        add_legend_box(layout_z, mp, [(r_lyr, "subgroup")],
                       x_mm=px + 1.8, y_mm=py + zh_mm - 1.8, ref_point=qc.QgsLayoutItem.LowerLeft, title="", font_pt=6.8, sym_w=3.8, sym_h=2.1)
        if idx == 1:
            add_scale_bar(layout_z, mp, right_x=px + zw_mm - 1.8, bottom_y=py + zh_mm - 1.8, seg_km=5.0, n_segs=3, font_pt=6.8)
        last_mp4 = mp

    add_legend_box(
        layout_z, last_mp4,
        [(ctx4["poly_border"], "hidden"), (ctx4["adm2"], "hidden"), (ctx4["dc"], "hidden")],
        x_mm=90.0, y_mm=84.0, ref_point=qc.QgsLayoutItem.UpperMiddle,
        title="", font_pt=7.2, ncol=3, sym_w=4.4, sym_h=2.2,
    )
    export_layout(proj_z, layout_z, WORK_DIR / "fig5cd_zoom_diff_pair.png", dpi=DPI_EXPORT, crop=False, as_jpeg=False, qgz_name="VJES_Fig5cd_Diffs.qgz")


# ==============================================================================
# FIGURE 6a-f: SIX-STAGE FLOOD PROPAGATION (500 DPI PNG FOR COMPOSITE)
# ==============================================================================
def build_fig6_6stages():
    proj = qc.QgsProject()
    proj.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    ctx = add_base_layers(proj, mode="5dist", border_mm=0.38)

    layout = qc.QgsPrintLayout(proj)
    layout.initializeDefaults()
    layout.setName("VJES_Fig6")
    layout.pageCollection().page(0).setPageSize(qc.QgsLayoutSize(304.0, 224.0, qc.QgsUnitTypes.LayoutMillimeters))

    stages = [
        ("(a) Early onset (t = 15 h)", DATA_HUONGA / "depth_15h_5dist.tif", 11.0, 15.5),
        ("(b) Bankfull overtopping (t = 30 h)", WORK_GIS / "depth_30h_5dist.tif", 110.0, 15.5),
        ("(c) Rapid floodplain surge (t = 39 h)", WORK_GIS / "depth_39h_5dist.tif", 209.0, 15.5),
        ("(d) Second-wave expansion (t = 57 h)", WORK_GIS / "depth_57h_5dist.tif", 11.0, 108.5),
        ("(e) Near-peak ponding (t = 84 h)", DATA_HUONGA / "depth_84h_5dist.tif", 110.0, 108.5),
        ("(f) Mainstem surge at SAR overpass (t = 102 h)", DATA_HUONGA / "depth_102h_5dist.tif", 209.0, 108.5),
    ]
    pw_mm, ph_mm = 84.0, 74.0
    last_mp, last_dep = None, None
    for idx, (tit, fn_path, px, py) in enumerate(stages):
        dep = qc.QgsRasterLayer(str(fn_path), "Flood depth (m)", "gdal")
        apply_discrete_bins(dep, DEPTH_6_BINS_EN, opacity=0.96)
        proj.addMapLayer(dep)

        add_panel_label(layout, tit, center_x=px + pw_mm / 2.0, top_y=py - 9.8, width_mm=pw_mm + 12.0, font_pt=9.0)
        mp = qc.QgsLayoutItemMap(layout)
        mp.attemptMove(qc.QgsLayoutPoint(px, py, qc.QgsUnitTypes.LayoutMillimeters))
        mp.attemptResize(qc.QgsLayoutSize(pw_mm, ph_mm, qc.QgsUnitTypes.LayoutMillimeters))
        mp.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
        mp.setExtent(qc.QgsRectangle(*EXT_5DIST_PANEL))
        mp.setLayers([ctx["dc"], ctx["poly_border"], ctx["adm2"], dep, ctx["pw"], ctx["hs"], ctx["poly_bg"], ctx["py_bg"], ctx["nb"], ctx["sea"]])
        mp.setKeepLayerSet(True)
        mp.setBackgroundColor(QColor("#F2F2EE"))
        mp.setFrameEnabled(True)
        mp.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.32, qc.QgsUnitTypes.LayoutMillimeters))
        configure_grid(mp, major_deg=0.20, minor_deg=0.04, font_pt=7.2, with_crosses=False,
                       show_top=True, show_bottom=True, show_left=True, show_right=True)
        layout.addLayoutItem(mp)
        add_north_arrow(layout, x_mm=px + pw_mm - 8.2, y_mm=py + 2.0, w_mm=6.0, h_mm=9.2)
        add_scale_bar(layout, mp, right_x=px + pw_mm - 2.0, bottom_y=py + ph_mm - 2.0, seg_km=10.0, n_segs=2, font_pt=7.0)
        last_mp, last_dep = mp, dep

    add_legend_box(
        layout, last_mp,
        [(ctx["poly_border"], "hidden"), (ctx["dc"], "hidden"), (ctx["pw"], "hidden"), (last_dep, "subgroup")],
        x_mm=152.0, y_mm=192.5, ref_point=qc.QgsLayoutItem.UpperMiddle,
        title="", font_pt=8.4, ncol=5, sym_w=4.8, sym_h=2.5, split_layer=True,
    )
    export_layout(proj, layout, WORK_DIR / "fig6abcdef_6stages.png", dpi=DPI_EXPORT, crop=False, as_jpeg=False, qgz_name="VJES_Fig7_6Stages.qgz")


# ==============================================================================
# FIGURE 8: TUY HOA VELOCITY, UNIT DISCHARGE & 6-CLASS FLOOD DEPTH (500 DPI JPEG)
# ==============================================================================
def build_fig7_dynamics_and_depth():
    proj = qc.QgsProject()
    proj.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    ctx = add_base_layers(proj, mode="4dist", border_mm=0.38, show_adm2_labels=True, adm2_font_pt=6.3)

    adm2_clean = qc.QgsVectorLayer(str(DATA_HUONGA / "adm2_4dist_utm.shp"), "District boundary", "ogr")
    adm2_clean.setRenderer(qc.QgsSingleSymbolRenderer(make_fill_symbol("#000000", "#666666", 0.15, pen_style=Qt.DashLine, brush_style=Qt.NoBrush)))
    proj.addMapLayer(adm2_clean)

    vel = qc.QgsRasterLayer(str(DATA_HUONGA / "vel_102h_4dist.tif"), "Velocity |U| (m/s)", "gdal")
    apply_discrete_bins(vel, [
        (0.30, "#FFF7BC", "0.05 – 0.30"), (0.60, "#FED976", "0.30 – 0.60"),
        (1.00, "#FEB24C", "0.60 – 1.00"), (1.50, "#FD8D3C", "1.00 – 1.50"),
        (2.20, "#F03B20", "1.50 – 2.20"), (99.0, "#99000D", "> 2.20"),
    ], opacity=0.95)
    proj.addMapLayer(vel)

    vpts = qc.QgsVectorLayer(str(DATA_HUONGA / "vel_pts_4dist.shp"), "Flow direction", "ogr")
    ms_arr = qc.QgsMarkerSymbol.createSimple({
        "name": "arrow", "color": "#111111", "outline_color": "#FFFFFF", "outline_width": "0.16", "size": "2.2", "angle": "90"
    })
    ms_arr.symbolLayer(0).setDataDefinedProperty(qc.QgsSymbolLayer.PropertyAngle, qc.QgsProperty.fromField("ANGLE_DEG"))
    vpts.setRenderer(qc.QgsSingleSymbolRenderer(ms_arr))
    proj.addMapLayer(vpts)

    qu = qc.QgsRasterLayer(str(DATA_HUONGA / "qunit_102h_4dist.tif"), "Unit discharge q (m²/s)", "gdal")
    apply_discrete_bins(qu, [
        (0.20, "#E0F3DB", "0.05 – 0.20"), (0.50, "#A8DDB5", "0.20 – 0.50"),
        (1.50, "#4EB3D3", "0.50 – 1.50"), (4.00, "#2B8CBE", "1.50 – 4.00"),
        (10.0, "#0868AC", "4.00 – 10.0"), (999., "#08306B", "> 10.0"),
    ], opacity=0.95)
    proj.addMapLayer(qu)

    dep = qc.QgsRasterLayer(str(DATA_HUONGA / "depth_102h_4dist.tif"), "Flood depth (m)", "gdal")
    apply_discrete_bins(dep, DEPTH_6_BINS_EN, opacity=0.96)
    proj.addMapLayer(dep)

    layout = qc.QgsPrintLayout(proj)
    layout.initializeDefaults()
    layout.setName("VJES_Fig7")
    layout.pageCollection().page(0).setPageSize(qc.QgsLayoutSize(256.0, 252.0, qc.QgsUnitTypes.LayoutMillimeters))

    zw, zh = 108.0, 86.0
    add_panel_label(layout, "(a) Flow velocity magnitude |U| and direction vectors", center_x=12.0 + zw / 2.0, top_y=4.8, width_mm=zw + 4.0, font_pt=8.3)
    mp_a = qc.QgsLayoutItemMap(layout)
    mp_a.attemptMove(qc.QgsLayoutPoint(12.0, 15.8, qc.QgsUnitTypes.LayoutMillimeters))
    mp_a.attemptResize(qc.QgsLayoutSize(zw, zh, qc.QgsUnitTypes.LayoutMillimeters))
    mp_a.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    mp_a.setExtent(qc.QgsRectangle(*EXT_4DIST_PAIR))
    mp_a.setLayers([ctx["dc"], vpts, ctx["poly_border"], adm2_clean, vel, ctx["pw"], ctx["hs"], ctx["poly_bg"], ctx["py_bg"], ctx["nb"], ctx["sea"]])
    mp_a.setKeepLayerSet(True)
    mp_a.setBackgroundColor(QColor("#F2F2EE"))
    mp_a.setFrameEnabled(True)
    mp_a.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.32, qc.QgsUnitTypes.LayoutMillimeters))
    configure_grid(mp_a, major_deg=0.15, minor_deg=0.03, font_pt=6.3, with_crosses=False, show_top=True, show_bottom=True, show_left=True, show_right=True)
    layout.addLayoutItem(mp_a)
    add_legend_box(layout, mp_a, [(ctx["poly_border"], "hidden"), (vpts, "hidden"), (ctx["dc"], "hidden")],
                   x_mm=14.0, y_mm=17.8, ref_point=qc.QgsLayoutItem.UpperLeft, title="", font_pt=5.4, sym_w=3.6, sym_h=2.0)
    add_legend_box(layout, mp_a, [(vel, "subgroup")],
                   x_mm=14.0, y_mm=15.8 + zh - 2.0, ref_point=qc.QgsLayoutItem.LowerLeft, title="", font_pt=5.5, sym_w=3.6, sym_h=2.0)
    add_north_arrow(layout, x_mm=12.0 + zw - 9.4, y_mm=17.8, w_mm=6.6, h_mm=10.2)
    add_scale_bar(layout, mp_a, right_x=12.0 + zw - 2.2, bottom_y=15.8 + zh - 2.0, seg_km=5.0, n_segs=3, font_pt=6.1)

    add_panel_label(layout, "(b) Unit discharge q = h |U|", center_x=136.0 + zw / 2.0, top_y=4.8, width_mm=zw + 4.0, font_pt=8.3)
    mp_b = qc.QgsLayoutItemMap(layout)
    mp_b.attemptMove(qc.QgsLayoutPoint(136.0, 15.8, qc.QgsUnitTypes.LayoutMillimeters))
    mp_b.attemptResize(qc.QgsLayoutSize(zw, zh, qc.QgsUnitTypes.LayoutMillimeters))
    mp_b.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    mp_b.setExtent(qc.QgsRectangle(*EXT_4DIST_PAIR))
    mp_b.setLayers([ctx["dc"], ctx["poly_border"], adm2_clean, qu, ctx["pw"], ctx["hs"], ctx["poly_bg"], ctx["py_bg"], ctx["nb"], ctx["sea"]])
    mp_b.setKeepLayerSet(True)
    mp_b.setBackgroundColor(QColor("#F2F2EE"))
    mp_b.setFrameEnabled(True)
    mp_b.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.32, qc.QgsUnitTypes.LayoutMillimeters))
    configure_grid(mp_b, major_deg=0.15, minor_deg=0.03, font_pt=6.3, with_crosses=False, show_top=True, show_bottom=True, show_left=True, show_right=True)
    layout.addLayoutItem(mp_b)
    add_legend_box(layout, mp_b, [(ctx["poly_border"], "hidden"), (ctx["dc"], "hidden")],
                   x_mm=138.0, y_mm=17.8, ref_point=qc.QgsLayoutItem.UpperLeft, title="", font_pt=5.4, sym_w=3.6, sym_h=2.0)
    add_legend_box(layout, mp_b, [(qu, "subgroup")],
                   x_mm=138.0, y_mm=15.8 + zh - 2.0, ref_point=qc.QgsLayoutItem.LowerLeft, title="", font_pt=5.5, sym_w=3.6, sym_h=2.0)
    add_north_arrow(layout, x_mm=136.0 + zw - 9.4, y_mm=17.8, w_mm=6.6, h_mm=10.2)
    add_scale_bar(layout, mp_b, right_x=136.0 + zw - 2.2, bottom_y=15.8 + zh - 2.0, seg_km=5.0, n_segs=3, font_pt=6.1)

    cw, ch, cx, cy = 156.0, 120.0, 50.0, 120.0
    add_panel_label(layout, "(c) Six-class flood depth map across Tuy Hoa Plain (CENTRAL, t = 102 h)", center_x=cx + cw / 2.0, top_y=cy - 10.6, width_mm=cw + 20.0, font_pt=8.5)
    mp_c = qc.QgsLayoutItemMap(layout)
    mp_c.attemptMove(qc.QgsLayoutPoint(cx, cy, qc.QgsUnitTypes.LayoutMillimeters))
    mp_c.attemptResize(qc.QgsLayoutSize(cw, ch, qc.QgsUnitTypes.LayoutMillimeters))
    mp_c.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    mp_c.setExtent(qc.QgsRectangle(*EXT_4DIST_SINGLE))
    mp_c.setLayers([ctx["dc"], ctx["poly_border"], ctx["adm2"], dep, ctx["pw"], ctx["hs"], ctx["poly_bg"], ctx["py_bg"], ctx["nb"], ctx["sea"]])
    mp_c.setKeepLayerSet(True)
    mp_c.setBackgroundColor(QColor("#F2F2EE"))
    mp_c.setFrameEnabled(True)
    mp_c.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.35, qc.QgsUnitTypes.LayoutMillimeters))
    configure_grid(mp_c, major_deg=0.15, minor_deg=0.03, font_pt=6.8, with_crosses=False, show_top=True, show_bottom=True, show_left=True, show_right=True)
    layout.addLayoutItem(mp_c)
    add_legend_box(layout, mp_c, [(ctx["poly_border"], "hidden"), (ctx["adm2"], "hidden"), (ctx["dc"], "hidden")],
                   x_mm=cx + 2.8, y_mm=cy + 2.8, ref_point=qc.QgsLayoutItem.UpperLeft, title="", font_pt=6.2, sym_w=4.0, sym_h=2.2)
    add_legend_box(layout, mp_c, [(dep, "subgroup")],
                   x_mm=cx + 2.8, y_mm=cy + ch - 2.8, ref_point=qc.QgsLayoutItem.LowerLeft, title="", font_pt=6.3, sym_w=4.0, sym_h=2.2)
    add_north_arrow(layout, x_mm=cx + cw - 11.0, y_mm=cy + 2.8, w_mm=7.4, h_mm=11.4)
    add_scale_bar(layout, mp_c, right_x=cx + cw - 3.0, bottom_y=cy + ch - 2.6, seg_km=5.0, n_segs=3, unit_lbl="km", font_pt=6.8)

    export_layout(proj, layout, SUB_DIR / "Figure 8.jpg", dpi=DPI_EXPORT, crop=True, as_jpeg=True, qgz_name="VJES_Fig8_DynamicsDepth.qgz")


# ==============================================================================
# FIGURE 9: SENTINEL-1A SAR BEFORE & AFTER HAND <= 15 M FILTERING (2x3, 500 DPI)
# ==============================================================================
def build_fig9_sar_hand_validation():
    proj = qc.QgsProject()
    proj.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    ctx = add_base_layers(proj, mode="5dist", border_mm=0.38)

    s_raw = qc.QgsRasterLayer(str(DATA_HAND / "sar_raw_5dist.tif"), "SAR Otsu raw", "gdal")
    apply_paletted(s_raw, [
        (1, "#15609C", "Raw SAR floodwater"),
        (2, "#D5D5D3", "Outside valid swath"),
    ], opacity=0.94)
    proj.addMapLayer(s_raw)

    s_split = qc.QgsRasterLayer(str(DATA_HAND / "sar_hand_split_5dist.tif"), "SAR HAND <= 15 m", "gdal")
    apply_paletted(s_split, [
        (1, "#15609C", "SAR retained (HAND ≤ 15 m)"),
        (2, "#D73027", "Shadow removed (HAND > 15 m)"),
        (3, "#D5D5D3", "Outside valid swath"),
    ], opacity=0.94)
    proj.addMapLayer(s_split)

    s_cent = qc.QgsRasterLayer(str(DATA_HAND / "sar_cont_cent_hand15_5dist.tif"), "CENTRAL vs HAND SAR", "gdal")
    apply_paletted(s_cent, [
        (1, "#238B45", "True Positive (TP)"),
        (2, "#D95F0E", "False Positive (FP)"),
        (3, "#2B8CBE", "False Negative (FN)"),
    ], opacity=0.94)
    proj.addMapLayer(s_cent)

    s_cent_bg = qc.QgsRasterLayer(str(DATA_HAND / "sar_raw_5dist.tif"), "SwathBg", "gdal")
    apply_paletted(s_cent_bg, [(2, "#D5D5D3", "Outside valid swath")], opacity=0.94)
    proj.addMapLayer(s_cent_bg)

    zoom_box = qc.QgsVectorLayer("Polygon?crs=epsg:32649", "Zoomed detail extent", "memory")
    pr_z = zoom_box.dataProvider()
    x0_z, y0_z, x1_z, y1_z = EXT_ZOOM_SAR
    ft_z = qc.QgsFeature()
    ft_z.setGeometry(qc.QgsGeometry.fromRect(qc.QgsRectangle(x0_z, y0_z, x1_z, y1_z)))
    pr_z.addFeature(ft_z)
    zoom_box.updateExtents()
    zoom_box.setRenderer(qc.QgsSingleSymbolRenderer(
        make_fill_symbol("#000000", "#C62828", 0.48, pen_style=Qt.DashLine, brush_style=Qt.NoBrush)
    ))
    proj.addMapLayer(zoom_box)

    layout = qc.QgsPrintLayout(proj)
    layout.initializeDefaults()
    layout.setName("VJES_Fig9")
    layout.pageCollection().page(0).setPageSize(qc.QgsLayoutSize(180.0, 188.0, qc.QgsUnitTypes.LayoutMillimeters))

    panels = [
        ("(a) Raw Otsu SAR mask\n(516.84 km²; −8.83 dB)", "(a') Zoom: Western slopes & Ba River", [s_raw], 11.0),
        ("(b) HAND ≤ 15 m filter\n(105.54 km² shadow removed)", "(b') Zoom: Mountain-shadow removal (red)", [s_split], 65.0),
        ("(c) CENTRAL vs. filtered SAR\n(CSI = 42.63%; Recall = 65.92%)", "(c') Zoom: Detailed TP / FP / FN", [s_cent, s_cent_bg], 119.0),
    ]
    pw_mm, ph_top, py_top = 50.0, 59.8, 18.5
    ph_bot, py_bot = 48.4, 95.5
    last_mp = None
    for idx, (tit_top, tit_bot, r_lyrs, px) in enumerate(panels):
        add_panel_label(layout, tit_top, center_x=px + pw_mm / 2.0, top_y=2.0, width_mm=pw_mm + 4.0, height_mm=10.5, font_pt=7.4)
        mp = qc.QgsLayoutItemMap(layout)
        mp.attemptMove(qc.QgsLayoutPoint(px, py_top, qc.QgsUnitTypes.LayoutMillimeters))
        mp.attemptResize(qc.QgsLayoutSize(pw_mm, ph_top, qc.QgsUnitTypes.LayoutMillimeters))
        mp.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
        mp.setExtent(qc.QgsRectangle(*EXT_5DIST_SAR_TIGHT))
        mp.setLayers([zoom_box, ctx["dc"], ctx["poly_border"], ctx["adm2"]] + r_lyrs + [ctx["hs"], ctx["poly_bg"], ctx["py_bg"], ctx["nb"], ctx["sea"]])
        mp.setKeepLayerSet(True)
        mp.setBackgroundColor(QColor("#F2F2EE"))
        mp.setFrameEnabled(True)
        mp.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.32, qc.QgsUnitTypes.LayoutMillimeters))
        configure_grid(
            mp, major_deg=0.20, minor_deg=0.04, font_pt=6.8, with_crosses=False,
            show_top=True, show_bottom=False, show_left=(idx == 0), show_right=(idx == 2),
        )
        layout.addLayoutItem(mp)
        if idx == 0:
            add_north_arrow(layout, x_mm=px + pw_mm - 7.8, y_mm=py_top + 1.8, w_mm=5.6, h_mm=8.4)
        if idx == 2:
            add_scale_bar(layout, mp, right_x=px + pw_mm - 1.6, bottom_y=py_top + ph_top - 1.6, seg_km=10.0, n_segs=2, font_pt=6.6)

        add_panel_label(layout, tit_bot, center_x=px + pw_mm / 2.0, top_y=85.5, width_mm=pw_mm + 4.0, height_mm=7.2, font_pt=7.3)
        mp_z = qc.QgsLayoutItemMap(layout)
        mp_z.attemptMove(qc.QgsLayoutPoint(px, py_bot, qc.QgsUnitTypes.LayoutMillimeters))
        mp_z.attemptResize(qc.QgsLayoutSize(pw_mm, ph_bot, qc.QgsUnitTypes.LayoutMillimeters))
        mp_z.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
        mp_z.setExtent(qc.QgsRectangle(*EXT_ZOOM_SAR))
        mp_z.setLayers([ctx["dc"], ctx["poly_border"], ctx["adm2"]] + r_lyrs + [ctx["hs"], ctx["poly_bg"], ctx["py_bg"], ctx["nb"], ctx["sea"]])
        mp_z.setKeepLayerSet(True)
        mp_z.setBackgroundColor(QColor("#F2F2EE"))
        mp_z.setFrameEnabled(True)
        mp_z.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.45, qc.QgsUnitTypes.LayoutMillimeters))
        mp_z.setFrameStrokeColor(QColor("#C62828"))
        configure_grid(
            mp_z, major_deg=0.15, minor_deg=0.05, font_pt=6.8, with_crosses=False,
            show_top=False, show_bottom=True, show_left=(idx == 0), show_right=(idx == 2),
        )
        layout.addLayoutItem(mp_z)
        if idx == 2:
            add_scale_bar(layout, mp_z, right_x=px + pw_mm - 1.6, bottom_y=py_bot + ph_bot - 1.6, seg_km=5.0, n_segs=2, font_pt=6.6)
        last_mp = mp_z

    add_legend_box(
        layout, last_mp,
        [(ctx["poly_border"], "hidden"), (ctx["dc"], "hidden"), (zoom_box, "hidden"), (s_split, "hidden"), (s_cent, "hidden")],
        x_mm=90.0, y_mm=153.5, ref_point=qc.QgsLayoutItem.UpperMiddle,
        title="", font_pt=7.0, ncol=3, sym_w=4.2, sym_h=2.3, split_layer=True,
    )
    export_layout(proj, layout, SUB_DIR / "Figure 9.jpg", dpi=DPI_EXPORT, crop=False, as_jpeg=True, qgz_name="VJES_Fig9_SAR_HAND_Validation.qgz")


# ==============================================================================
# FIGURE 11: BUILT-UP/CROPLAND EXPOSURE & 4-LEVEL COMPOSITE HAZARD ZONING (500 DPI JPEG)
# ==============================================================================
def build_fig10_exposure_and_hazard():
    proj = qc.QgsProject()
    proj.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
    ctx = add_base_layers(proj, mode="4dist", border_mm=0.38, show_adm2_labels=True, adm2_font_pt=5.8)

    roads = qc.QgsVectorLayer(str(DATA_HUONGA / "roads_4dist_utm.shp"), "Major highways", "ogr")
    roads.setRenderer(qc.QgsSingleSymbolRenderer(make_line_symbol("#7F4F24", 0.20)))
    proj.addMapLayer(roads)

    exp = qc.QgsRasterLayer(str(DATA_HUONGA / "exposure_4dist.tif"), "Flood exposure (CENTRAL, 102 h)", "gdal")
    apply_paletted(exp, [
        (1, "#800026", "Built-up > 1.0 m"),
        (2, "#E31A1C", "Built-up 0.3–1.0 m"),
        (3, "#EC7014", "Cropland > 1.0 m"),
        (4, "#FEC44F", "Cropland 0.3–1.0 m"),
        (5, "#9ECAE1", "Other land > 0.3 m"),
        (6, "#D9E8D4", "Unflooded"),
    ], opacity=0.94, blend_multiply=True)
    proj.addMapLayer(exp)

    warn = qc.QgsRasterLayer(str(DATA_HUONGA / "warning_4dist.tif"), "Composite hazard (h in m; q in m²/s)", "gdal")
    apply_paletted(warn, [
        (1, "#74C476", "Level 1 – Low (h ≤ 0.5, q ≤ 0.5)"),
        (2, "#FFED6F", "Level 2 – Moderate (h ≤ 1.0 or q ≤ 1.0)"),
        (3, "#FD8D3C", "Level 3 – High (h ≤ 2.0 or q ≤ 1.5)"),
        (4, "#CB181D", "Level 4 – Very High (h > 2.0 or q > 1.5)"),
    ], opacity=0.94, blend_multiply=True)
    proj.addMapLayer(warn)

    layout = qc.QgsPrintLayout(proj)
    layout.initializeDefaults()
    layout.setName("VJES_Fig10")
    layout.pageCollection().page(0).setPageSize(qc.QgsLayoutSize(256.0, 114.0, qc.QgsUnitTypes.LayoutMillimeters))

    zw_mm, zh_mm = 108.0, 86.0
    for tit, r_lyr, px, py in [
        ("(a) Flood exposure of built-up and cropland (t = 102 h)", exp, 12.0, 16.0),
        ("(b) Four-level composite flood hazard zoning (t = 102 h)", warn, 136.0, 16.0),
    ]:
        add_panel_label(layout, tit, center_x=px + zw_mm / 2.0, top_y=py - 11.2, width_mm=zw_mm + 8.0, font_pt=8.2)
        mp = qc.QgsLayoutItemMap(layout)
        mp.attemptMove(qc.QgsLayoutPoint(px, py, qc.QgsUnitTypes.LayoutMillimeters))
        mp.attemptResize(qc.QgsLayoutSize(zw_mm, zh_mm, qc.QgsUnitTypes.LayoutMillimeters))
        mp.setCrs(qc.QgsCoordinateReferenceSystem("EPSG:32649"))
        mp.setExtent(qc.QgsRectangle(*EXT_4DIST_PAIR))
        mp.setLayers([ctx["dc"], ctx["poly_border"], roads, ctx["adm2"], r_lyr, ctx["pw"], ctx["hs"], ctx["poly_bg"], ctx["py_bg"], ctx["nb"], ctx["sea"]])
        mp.setKeepLayerSet(True)
        mp.setBackgroundColor(QColor("#F2F2EE"))
        mp.setFrameEnabled(True)
        mp.setFrameStrokeWidth(qc.QgsLayoutMeasurement(0.32, qc.QgsUnitTypes.LayoutMillimeters))
        configure_grid(mp, major_deg=0.15, minor_deg=0.03, font_pt=6.3, with_crosses=False,
                       show_top=True, show_bottom=True, show_left=True, show_right=True)
        layout.addLayoutItem(mp)
        add_legend_box(layout, mp, [(ctx["poly_border"], "hidden"), (roads, "hidden"), (ctx["dc"], "hidden")],
                       x_mm=px + 2.0, y_mm=py + 2.0, ref_point=qc.QgsLayoutItem.UpperLeft, title="", font_pt=5.2, sym_w=3.4, sym_h=1.9)
        add_legend_box(layout, mp, [(r_lyr, "subgroup")],
                       x_mm=px + 2.0, y_mm=py + zh_mm - 2.0, ref_point=qc.QgsLayoutItem.LowerLeft, title="", font_pt=5.3, sym_w=3.4, sym_h=1.9)
        add_north_arrow(layout, x_mm=px + zw_mm - 9.4, y_mm=py + 2.2, w_mm=6.6, h_mm=10.2)
        add_scale_bar(layout, mp, right_x=px + zw_mm - 2.2, bottom_y=py + zh_mm - 2.0, seg_km=5.0, n_segs=3, font_pt=6.1)

    export_layout(proj, layout, SUB_DIR / "Figure 11.jpg", dpi=DPI_EXPORT, crop=True, as_jpeg=True, qgz_name="VJES_Fig11_ExposureHazard.qgz")


def main():
    for d in (SUB_DIR, WORK_DIR, WORK_GIS, QGIS_PROJ_DIR):
        d.mkdir(parents=True, exist_ok=True)
    only = set(sys.argv[1:]) if len(sys.argv) > 1 else None
    qgs = qc.QgsApplication([], False)
    qgs.initQgis()
    pkg = qc.QgsApplication.pkgDataPath()
    if not only or "1" in only:
        build_fig1_study_area(pkg)
    if not only or "2" in only:
        build_fig2_four_inputs()
    if not only or "4" in only:
        build_fig4a_domain()
    if not only or "5" in only:
        build_fig5_maps()
    if not only or "7" in only or "6" in only:
        build_fig6_6stages()
    if not only or "8" in only or "7" in only:
        build_fig7_dynamics_and_depth()
    if not only or "9" in only or "8" in only:
        build_fig9_sar_hand_validation()
    if not only or "11" in only or "10" in only:
        build_fig10_exposure_and_hazard()
    print("[ALL NATIVE QGIS 3.44 MAPS EXPORTED SUCCESSFULLY AT 500 DPI]")
    sys.stdout.flush()
    os._exit(0)


if __name__ == "__main__":
    main()
