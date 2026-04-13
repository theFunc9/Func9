import pytest
from func9.signals.tx_density import calculate
from tests.conftest import make_snap


def test_high_density_apex():
    snap = make_snap(tx_count=5000, unique_wallets=500)  # ratio=10
    assert calculate(snap) == pytest.approx(100.0)


def test_density_five():
    snap = make_snap(tx_count=2500, unique_wallets=500)  # ratio=5
    score = calculate(snap)
    assert 85.0 <= score <= 100.0


def test_density_three():
    snap = make_snap(tx_count=1500, unique_wallets=500)  # ratio=3
    score = calculate(snap)
    assert 65.0 <= score <= 85.0


def test_density_two():
    snap = make_snap(tx_count=1000, unique_wallets=500)  # ratio=2
    score = calculate(snap)
    assert 45.0 <= score <= 65.0


def test_density_one():
    snap = make_snap(tx_count=500, unique_wallets=500)  # ratio=1
    score = calculate(snap)
    assert 25.0 <= score <= 45.0


def test_density_below_one():
    snap = make_snap(tx_count=200, unique_wallets=500)  # ratio=0.4
    score = calculate(snap)
    assert 0.0 <= score < 25.0


def test_zero_wallets_returns_zero():
    snap = make_snap(tx_count=0, unique_wallets=0)
    assert calculate(snap) == 0.0


def test_score_clamped_max():
    snap = make_snap(tx_count=100_000, unique_wallets=100)  # extreme ratio
    assert calculate(snap) <= 100.0


def test_score_clamped_min():
    snap = make_snap(tx_count=0, unique_wallets=500)
    assert calculate(snap) >= 0.0


def test_moderate_density():
    snap = make_snap(tx_count=1200, unique_wallets=400)  # ratio=3.0
    score = calculate(snap)
    assert score == pytest.approx(65.0)
