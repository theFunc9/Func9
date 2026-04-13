import pytest
from func9.signals.holder_momentum import calculate
from tests.conftest import make_snap


def test_strong_growth():
    snap = make_snap(holders_now=11000, holders_prev=10000)  # +10%
    score = calculate(snap)
    assert score == pytest.approx(80.0)


def test_moderate_growth():
    snap = make_snap(holders_now=10500, holders_prev=10000)  # +5%
    score = calculate(snap)
    assert score == pytest.approx(65.0)


def test_flat():
    snap = make_snap(holders_now=10000, holders_prev=10000)
    assert calculate(snap) == pytest.approx(50.0)


def test_slight_loss():
    snap = make_snap(holders_now=9800, holders_prev=10000)  # -2%
    score = calculate(snap)
    assert score == pytest.approx(44.0)


def test_strong_loss():
    snap = make_snap(holders_now=9000, holders_prev=10000)  # -10%
    score = calculate(snap)
    assert score == pytest.approx(20.0)


def test_zero_prev_returns_neutral():
    snap = make_snap(holders_now=1000, holders_prev=0)
    assert calculate(snap) == pytest.approx(50.0)


def test_score_clamped_max():
    snap = make_snap(holders_now=20000, holders_prev=10000)  # +100%
    assert calculate(snap) <= 100.0


def test_score_clamped_min():
    snap = make_snap(holders_now=1000, holders_prev=10000)  # -90%
    assert calculate(snap) >= 0.0


def test_small_growth():
    snap = make_snap(holders_now=8500, holders_prev=8000)  # +6.25%
    score = calculate(snap)
    assert score > 50.0


def test_bearish_bias_on_loss():
    snap = make_snap(holders_now=7000, holders_prev=8000)
    assert calculate(snap) < 50.0
