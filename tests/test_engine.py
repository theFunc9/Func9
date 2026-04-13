import pytest
from func9.engine import Func9Engine
from func9.models import Func9State, SignalBias
from tests.conftest import make_snap


engine = Func9Engine()


def test_default_snap_returns_analysis():
    result = engine.analyze(make_snap())
    assert result.func9_index >= 0.0
    assert result.func9_index <= 100.0


def test_bullish_setup():
    snap = make_snap(
        tx_count=2000, unique_wallets=400,        # density=5.0 → high
        holders_now=9000, holders_prev=8000,       # +12.5% → bullish
        bid_depth=800_000, ask_depth=200_000,      # bid dominant
        volume_now=1_200_000, volume_prev=600_000, # volume doubled
        price_now=0.050, price_ma_short=0.043, price_ma_long=0.038,
    )
    result = engine.analyze(snap)
    assert result.func9_index > 60.0
    assert result.bias == SignalBias.BULLISH


def test_bearish_setup():
    snap = make_snap(
        tx_count=300, unique_wallets=400,          # density=0.75 → low
        holders_now=7500, holders_prev=8000,        # -6.25% → losing holders
        bid_depth=200_000, ask_depth=800_000,       # ask dominant
        volume_now=300_000, volume_prev=600_000,    # volume halved
        price_now=0.032, price_ma_short=0.043, price_ma_long=0.042,
    )
    result = engine.analyze(snap)
    assert result.func9_index < 50.0
    assert result.bias == SignalBias.BEARISH


def test_state_apex():
    snap = make_snap(
        tx_count=5000, unique_wallets=500,
        holders_now=12000, holders_prev=10000,
        bid_depth=900_000, ask_depth=100_000,
        volume_now=2_000_000, volume_prev=500_000,
        price_now=0.060, price_ma_short=0.045, price_ma_long=0.040,
    )
    result = engine.analyze(snap)
    assert result.state == Func9State.APEX


def test_state_void():
    snap = make_snap(
        tx_count=100, unique_wallets=500,
        holders_now=7000, holders_prev=9000,
        bid_depth=100_000, ask_depth=900_000,
        volume_now=50_000, volume_prev=600_000,
        price_now=0.025, price_ma_short=0.050, price_ma_long=0.055,
    )
    result = engine.analyze(snap)
    assert result.state in (Func9State.VOID, Func9State.LATENT)


def test_strength_range():
    result = engine.analyze(make_snap())
    assert 0.0 <= result.strength <= 1.0


def test_all_signals_returned():
    result = engine.analyze(make_snap())
    assert result.tx_density is not None
    assert result.holder_momentum is not None
    assert result.liquidity_pressure is not None
    assert result.price_function is not None
    assert result.activity_decay is not None


def test_index_rounded():
    result = engine.analyze(make_snap())
    assert result.func9_index == round(result.func9_index, 2)


def test_strength_high_when_index_extreme():
    snap = make_snap(
        tx_count=5000, unique_wallets=500,
        holders_now=12000, holders_prev=10000,
        bid_depth=950_000, ask_depth=50_000,
        volume_now=3_000_000, volume_prev=500_000,
        price_now=0.065, price_ma_short=0.045, price_ma_long=0.038,
    )
    result = engine.analyze(snap)
    assert result.strength > 0.3


def test_neutral_balanced_setup():
    snap = make_snap(
        tx_count=600, unique_wallets=400,
        holders_now=8050, holders_prev=8000,
        bid_depth=500_000, ask_depth=500_000,
        volume_now=610_000, volume_prev=600_000,
        price_now=0.043, price_ma_short=0.043, price_ma_long=0.043,
    )
    result = engine.analyze(snap)
    assert result.bias == SignalBias.NEUTRAL


def test_engine_consistent():
    snap = make_snap()
    r1 = engine.analyze(snap)
    r2 = engine.analyze(snap)
    assert r1.func9_index == r2.func9_index
