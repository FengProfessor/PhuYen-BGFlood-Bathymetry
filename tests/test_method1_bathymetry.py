# -*- coding: utf-8 -*-
"""Portable unit tests for Method 1 river bathymetry carving (`src/bathymetry/v49_method1_dhg_clamped.py`)."""
from __future__ import annotations

import math
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src" / "bathymetry"))

from v49_method1_dhg_clamped import (  # noqa: E402
    CANONICAL_MINMASK_M,
    GRID_SHAPE,
    build_dong_cam_mask,
    clamp_bed_elevation,
    classify_river_system,
    raised_cosine_weights_vectorized,
    split_pipe,
)


def test_split_pipe_handles_edge_inputs() -> None:
    assert split_pipe(None) == []
    assert split_pipe(float("nan")) == []
    assert split_pipe("") == []
    assert split_pipe("  ") == []
    assert split_pipe("W20_0001 | W20_0007 | ") == ["W20_0001", "W20_0007"]


def test_dong_cam_mask_exact_187_cells() -> None:
    mask = build_dong_cam_mask(GRID_SHAPE)
    assert mask.shape == (2100, 2100)
    assert mask.dtype == bool
    assert int(mask.sum()) == 187
    assert mask[1272, 1212] is np.True_
    assert mask[1288, 1222] is np.True_
    assert mask[1271, 1212] is np.False_
    assert mask[1289, 1222] is np.False_


def test_classify_river_system_and_canal_exclusion() -> None:
    assert classify_river_system(41347969, "HYDRORIVERS") == "Song_Ba"
    assert classify_river_system(41349827, "HYDRORIVERS") == "Song_Ban_Thach"
    assert classify_river_system(41342672, "HYDRORIVERS") == "Song_Ky_Lo"
    assert classify_river_system(41344017, "HYDRORIVERS") == "Dam_O_Loan"
    assert classify_river_system(41347969, "LEGACY_CANAL_CANDIDATE") == "Kenh_Dong_Cam_Forbidden"
    assert classify_river_system(None, "HYDRORIVERS") == "Other"
    assert classify_river_system("invalid", "HYDRORIVERS") == "Other"


def test_raised_cosine_weights_symmetry_and_monotonicity() -> None:
    half_w = 100.0
    dists = np.array([-5.0, 0.0, 25.0, 50.0, 75.0, 100.0, 150.0], dtype=np.float64)
    w = raised_cosine_weights_vectorized(dists, half_w)
    assert math.isclose(w[0], 1.0, rel_tol=1e-12)
    assert math.isclose(w[1], 1.0, rel_tol=1e-12)
    assert math.isclose(w[3], 0.5, rel_tol=1e-12)
    assert w[5] == 0.0
    assert w[6] == 0.0
    assert np.all(np.diff(w[1:6]) < 0.0)


def test_raised_cosine_thalweg_override_and_validation() -> None:
    dists = np.array([40.0, 80.0], dtype=np.float64)
    thalweg = np.array([True, False])
    w = raised_cosine_weights_vectorized(dists, 50.0, is_thalweg=thalweg)
    assert w[0] == 1.0
    assert w[1] == 0.0
    with pytest.raises(ValueError, match="half_width_m must be positive and finite"):
        raised_cosine_weights_vectorized(np.array([10.0]), 0.0)


def test_clamp_bed_elevation_floor_and_non_raising() -> None:
    z_surf = np.array([[0.20, -3.00, 5.00, -3.80]], dtype=np.float32)
    dz = np.array([[4.50, 0.8117, 1.20, 1.00]], dtype=np.float32)
    z_new, eff_dz, clamped_cnt = clamp_bed_elevation(z_surf, dz, z_floor=-3.50)
    assert clamped_cnt == 3
    assert math.isclose(float(z_new[0, 0]), -3.50, abs_tol=1e-6)
    assert math.isclose(float(z_new[0, 1]), -3.50, abs_tol=1e-6)
    assert math.isclose(float(z_new[0, 2]), 3.80, abs_tol=1e-6)
    assert math.isclose(float(z_new[0, 3]), -3.80, abs_tol=1e-6)
    assert float(eff_dz[0, 3]) == 0.0
    assert np.all(z_new <= z_surf + 1e-6)
    assert np.all(z_new[:1, :3] > CANONICAL_MINMASK_M)


def test_clamp_rejects_floor_at_or_below_minmask() -> None:
    with pytest.raises(ValueError, match="must be strictly above canonical minmask"):
        clamp_bed_elevation(np.array([1.0], dtype=np.float32), np.array([0.5], dtype=np.float32), z_floor=-4.0)


def test_reach_table_config_invariants() -> None:
    df = pd.read_csv(REPO_ROOT / "configs" / "V49_Method1_Reach_Table.csv")
    assert len(df) == 370
    assert int(df["in_scope_b1_41"].sum()) == 41
    canals = df[df["source_type"] == "LEGACY_CANAL_CANDIDATE"]
    assert len(canals) == 2
    for col in ("in_v49_e_2", "in_scope_a_21", "in_scope_b1_41", "in_scope_b2_82", "in_scope_b3_89"):
        assert not canals[col].any(), f"Forbidden canal leaked into {col}"
