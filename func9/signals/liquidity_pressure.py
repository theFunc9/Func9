from func9.models import Func9Snapshot


def calculate(snap: Func9Snapshot) -> float:
    """
    Liquidity pressure: combines bid-side dominance with volume acceleration.
    liq_score  = bid / (bid + ask) * 100
    vol_score  = min(volume_now / volume_prev, 3.0) / 3.0 * 100
    combined   = liq_score * 0.60 + vol_score * 0.40
    """
    total_depth = snap.bid_depth + snap.ask_depth
    liq_score = snap.bid_depth / total_depth * 100.0 if total_depth > 0 else 50.0

    if snap.volume_prev == 0:
        vol_score = 50.0
    else:
        vol_ratio = min(snap.volume_now / snap.volume_prev, 3.0)
        vol_score = vol_ratio / 3.0 * 100.0

    combined = liq_score * 0.60 + vol_score * 0.40
    return max(0.0, min(100.0, combined))
