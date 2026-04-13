import pytest
from func9.signals.liquidity_pressure import calculate
from tests.conftest import make_snap


def test_full_bid_dominance_high_volume():
    snap = make_snap(bid_depth=1_000_000, ask_depth=0, volume_now=900_000, volume_prev=300_000)
    score = calculate(snap)
    assert score == pytest.approx(100.0)


def test_balanced_depth_flat_volume():
    snap = make_snap(bid_depth=500_000, ask_depth=500_000, volume_now=600_000, volume_prev=600_000)
    score = calculate(snap)
    assert score == pytest.approx(50.0 * 0.60 + (1.0 / 3.0 * 100.0) * 0.40)


def test_ask_dominant():
    snap = make_snap(bid_depth=200_000, ask_depth=800_000, volume_now=600_000, volume_prev=600_000)
    score = calculate(snap)
    assert score < 50.0


def test_volume_tripled():
    snap = make_snap(bid_depth=600_000, ask_depth=300_000, volume_now=1_800_000, volume_prev=600_000)
    score = calculate(snap)
    assert score > 70.0


def test_volume_collapsed():
    snap = make_snap(bid_depth=500_000, ask_depth=500_000, volume_now=100_000, volume_prev=600_000)
    score = calculate(snap)
    assert score < 50.0


def test_zero_depth_returns_neutral():
    snap = make_snap(bid_depth=0, ask_depth=0, volume_now=600_000, volume_prev=600_000)
    score = calculate(snap)
    assert score == pytest.approx(50.0 * 0.60 + (1.0 / 3.0 * 100.0) * 0.40)


def test_zero_prev_volume_returns_neutral_vol():
    snap = make_snap(bid_depth=600_000, ask_depth=300_000, volume_now=600_000, volume_prev=0)
    score = calculate(snap)
    liq = 600_000 / 900_000 * 100.0
    expected = liq * 0.60 + 50.0 * 0.40
    assert score == pytest.approx(expected)


def test_score_bounded():
    snap = make_snap(bid_depth=999_999, ask_depth=1, volume_now=10_000_000, volume_prev=100)
    assert 0.0 <= calculate(snap) <= 100.0


def test_vol_capped_at_triple():
    snap = make_snap(bid_depth=500_000, ask_depth=500_000, volume_now=10_000_000, volume_prev=100_000)
    score = calculate(snap)
    # vol_score capped at 3x → 100.0; liq_score = 50.0
    assert score == pytest.approx(50.0 * 0.60 + 100.0 * 0.40)


def test_default_snap():
    from tests.conftest import make_snap as ms
    snap = ms()
    score = calculate(snap)
    assert 0.0 <= score <= 100.0
