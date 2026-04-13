from func9.models import Func9Snapshot, Func9Analysis, Func9State, SignalBias
from tests.conftest import make_snap


def test_snapshot_fields():
    snap = make_snap()
    assert snap.tx_count == 1200
    assert snap.unique_wallets == 400
    assert snap.holders_now == 8500
    assert snap.holders_prev == 8000


def test_snapshot_price_fields():
    snap = make_snap(price_now=0.10, price_ma_short=0.09, price_ma_long=0.08)
    assert snap.price_now == 0.10
    assert snap.price_ma_short == 0.09
    assert snap.price_ma_long == 0.08


def test_snapshot_volume_fields():
    snap = make_snap(volume_now=1_000_000, volume_prev=500_000)
    assert snap.volume_now == 1_000_000
    assert snap.volume_prev == 500_000


def test_snapshot_depth_fields():
    snap = make_snap(bid_depth=800_000, ask_depth=200_000)
    assert snap.bid_depth == 800_000
    assert snap.ask_depth == 200_000


def test_state_enum_values():
    assert Func9State.VOID == "VOID"
    assert Func9State.LATENT == "LATENT"
    assert Func9State.BUILDING == "BUILDING"
    assert Func9State.SURGING == "SURGING"
    assert Func9State.APEX == "APEX"


def test_bias_enum_values():
    assert SignalBias.BULLISH == "BULLISH"
    assert SignalBias.BEARISH == "BEARISH"
    assert SignalBias.NEUTRAL == "NEUTRAL"


def test_analysis_dataclass():
    analysis = Func9Analysis(
        func9_index=72.5,
        state=Func9State.SURGING,
        bias=SignalBias.BULLISH,
        strength=0.45,
        tx_density=80.0,
        holder_momentum=70.0,
        liquidity_pressure=65.0,
        price_function=75.0,
        activity_decay=60.0,
    )
    assert analysis.func9_index == 72.5
    assert analysis.state == Func9State.SURGING
    assert analysis.bias == SignalBias.BULLISH


def test_snapshot_zero_wallets():
    snap = make_snap(unique_wallets=0, tx_count=0)
    assert snap.unique_wallets == 0
    assert snap.tx_count == 0
