import pytest
from func9.signals.activity_decay import calculate
from tests.conftest import make_snap


def test_volume_doubled():
    snap = make_snap(volume_now=1_200_000, volume_prev=600_000)  # ratio=2.0
    assert calculate(snap) == pytest.approx(90.0)


def test_volume_flat():
    snap = make_snap(volume_now=600_000, volume_prev=600_000)  # ratio=1.0
    assert calculate(snap) == pytest.approx(50.0)


def test_volume_halved():
    snap = make_snap(volume_now=300_000, volume_prev=600_000)  # ratio=0.5
    assert calculate(snap) == pytest.approx(30.0)


def test_volume_quadrupled_capped():
    snap = make_snap(volume_now=2_400_000, volume_prev=600_000)  # ratio=4.0 → cap
    assert calculate(snap) == pytest.approx(100.0)


def test_score_never_exceeds_100():
    snap = make_snap(volume_now=100_000_000, volume_prev=1_000)
    assert calculate(snap) <= 100.0


def test_score_never_below_zero():
    snap = make_snap(volume_now=0, volume_prev=600_000)
    assert calculate(snap) >= 0.0


def test_zero_prev_volume_returns_neutral():
    snap = make_snap(volume_now=600_000, volume_prev=0)
    assert calculate(snap) == pytest.approx(50.0)


def test_slight_increase():
    snap = make_snap(volume_now=660_000, volume_prev=600_000)  # ratio=1.1
    score = calculate(snap)
    assert score > 50.0


def test_slight_decrease():
    snap = make_snap(volume_now=540_000, volume_prev=600_000)  # ratio=0.9
    score = calculate(snap)
    assert score < 50.0


def test_volume_tripled():
    snap = make_snap(volume_now=1_800_000, volume_prev=600_000)  # ratio=3.0
    score = calculate(snap)
    assert score == pytest.approx(100.0)
