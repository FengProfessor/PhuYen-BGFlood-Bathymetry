# -*- coding: utf-8 -*-
"""Verify OGC GeoPackage and QGIS project structural integrity."""
from __future__ import annotations

from pathlib import Path
import sqlite3
import zipfile

REPO_ROOT = Path(__file__).resolve().parents[1]
GPKG_PATH = REPO_ROOT / "gis" / "PhuYen_Flood_BGFlood_2021.gpkg"
QGZ_PATH = REPO_ROOT / "gis" / "PhuYen_Flood_BGFlood_2021.qgz"


def test_geopackage_schema_layers_views_rtree_and_metadata() -> None:
    assert GPKG_PATH.is_file(), f"Missing {GPKG_PATH}"
    con = sqlite3.connect(str(GPKG_PATH))
    try:
        contents = con.execute(
            "SELECT table_name, data_type, srs_id FROM gpkg_contents"
        ).fetchall()
        features = {name: srs for name, dtype, srs in contents if dtype == "features"}
        attrs = {name for name, dtype, _ in contents if dtype == "attributes"}

        expected_vectors = {
            "g2_b1_41_reaches",
            "g2_domain_63km",
            "g2_era5_16_nodes",
            "g2_hydraulic_structures",
            "g2_river_source_boxes",
            "g4_admin_districts_stats",
            "g4_flood_marks_20pts",
            "g4_study_5dist_boundary",
        }
        expected_spatial_views = {
            "v_sql_q1_district_deep_flood",
            "v_sql_q2_top_b1_reaches_hydraulics",
        }
        expected_attr_tables = {
            "tbl_bgflood_timeseries_35steps",
            "tbl_forcing_hourly_0_105h",
            "tbl_manning_il_cl_lut",
            "tbl_raster_catalog_qc",
        }
        expected_attr_views = {
            "v_sql_q3_hwm_plain_validation",
            "v_sql_q4_peak_forcing_vs_flood",
        }

        assert expected_vectors | expected_spatial_views == set(features.keys())
        assert all(srs == 32649 for srs in features.values())
        assert expected_attr_tables | expected_attr_views == attrs

        # Verify all 4 SQL views execute cleanly
        for view_name in expected_spatial_views | expected_attr_views:
            rows = con.execute(f"SELECT COUNT(*) FROM {view_name}").fetchone()[0]
            assert rows > 0, f"SQL view {view_name} returned 0 rows"

        # Verify 8 R-tree spatial indexes and ISO 19115 metadata
        rtree_roots = {
            r[0]
            for r in con.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'rtree_%_geom'"
            ).fetchall()
        }
        assert len(rtree_roots) == 8
        md_count = con.execute("SELECT COUNT(*) FROM gpkg_metadata").fetchone()[0]
        assert md_count >= 1
    finally:
        con.close()


def test_qgz_uses_relative_paths_only() -> None:
    assert QGZ_PATH.is_file(), f"Missing {QGZ_PATH}"
    with zipfile.ZipFile(QGZ_PATH, "r") as z:
        qgs_files = [n for n in z.namelist() if n.endswith(".qgs")]
        assert len(qgs_files) == 1
        xml_text = z.read(qgs_files[0]).decode("utf-8", errors="ignore")
    assert "D:\\" not in xml_text and "D:/" not in xml_text
    assert "C:\\" not in xml_text and "C:/" not in xml_text
    assert "PhuYen_Flood_BGFlood_2021.gpkg" in xml_text
