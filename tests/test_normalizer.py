import pytest
from func9.utils.normalizer import clamp, weighted_average, signal_alignment, func9_level


def test_clamp_within():
    assert clamp(55.0) == 55.0


def test_clamp_above():
    assert clamp(120.0) == 100.0


def test_clamp_below():
    assert clamp(-5.0) == 0.0


def test_clamp_boundary_zero():
    assert clamp(0.0) == 0.0


def test_clamp_boundary_hundred():
    assert clamp(100.0) == 100.0


def test_weighted_average_equal():
    scores = {"a": 70.0, "b": 30.0}
    weights = {"a": 0.5, "b": 0.5}
    assert weighted_average(scores, weights) == pytest.approx(50.0)


def test_weighted_average_skewed():
    scores = {"a": 100.0, "b": 0.0}
    weights = {"a": 0.70, "b": 0.30}
    assert weighted_average(scores, weights) == pytest.approx(70.0)


def test_weighted_average_clamped():
    scores = {"a": 150.0}
    weights = {"a": 1.0}
    assert weighted_average(scores, weights) == 100.0


def test_signal_alignment_all_high():
    assert signal_alignment({"a": 70.0, "b": 80.0, "c": 90.0}) == pytest.approx(1.0)


def test_signal_alignment_none_high():
    assert signal_alignment({"a": 20.0, "b": 30.0}) == pytest.approx(0.0)


def test_signal_alignment_half():
    assert signal_alignment({"a": 70.0, "b": 30.0}) == pytest.approx(0.5)


def test_func9_level_apex():
    assert func9_level(85.0) == "APEX"


def test_func9_level_void():
    assert func9_level(10.0) == "VOID"


def test_func9_level_building():
    assert func9_level(50.0) == "BUILDING"


def test_func9_level_surging():
    assert func9_level(65.0) == "SURGING"


def test_func9_level_latent():
    assert func9_level(25.0) == "LATENT"
