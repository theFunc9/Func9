import pytest
from func9.signals.price_function import calculate
from tests.conftest import make_snap


def test_price_above_both_mas():
    snap = make_snap(price_now=0.050, price_ma_short=0.045, price_ma_long=0.040)
    score = calculate(snap)
    assert score > 50.0


def test_price_below_both_mas():
    snap = make_snap(price_now=0.035, price_ma_short=0.045, price_ma_long=0.040)
    score = calculate(snap)
    assert score < 50.0


def test_price_at_short_ma():
    snap = make_snap(price_now=0.045, price_ma_short=0.045, price_ma_long=0.040)
    score = calculate(snap)
    # short_pos=0, long_pos>0 → slightly above 50
    assert score > 50.0


def test_price_at_both_mas():
    snap = make_snap(price_now=0.045, price_ma_short=0.045, price_ma_long=0.045)
    assert calculate(snap) == pytest.approx(50.0)


def test_strong_uptrend():
    snap = make_snap(price_now=0.060, price_ma_short=0.050, price_ma_long=0.045)
    score = calculate(snap)
    assert score > 70.0


def test_strong_downtrend():
    snap = make_snap(price_now=0.030, price_ma_short=0.045, price_ma_long=0.050)
    score = calculate(snap)
    assert score < 30.0


def test_zero_ma_short_handled():
    snap = make_snap(price_now=0.045, price_ma_short=0.0, price_ma_long=0.040)
    score = calculate(snap)
    assert 0.0 <= score <= 100.0


def test_zero_ma_long_handled():
    snap = make_snap(price_now=0.045, price_ma_short=0.043, price_ma_long=0.0)
    score = calculate(snap)
    assert 0.0 <= score <= 100.0


def test_score_clamped_max():
    snap = make_snap(price_now=1.0, price_ma_short=0.01, price_ma_long=0.01)
    assert calculate(snap) <= 100.0


def test_score_clamped_min():
    snap = make_snap(price_now=0.001, price_ma_short=1.0, price_ma_long=1.0)
    assert calculate(snap) >= 0.0
