from func9.models import Func9Snapshot


def calculate(snap: Func9Snapshot) -> float:
    """
    Price function: position of current price relative to short and long MAs.
    Measures whether price is functionally above or below its own trend.
    short_pos = (price_now - ma_short) / ma_short * 100
    long_pos  = (price_now - ma_long)  / ma_long  * 100
    score = clamp(50 + (short_pos * 0.50 + long_pos * 0.50) * 5)
    """
    short_pos = 0.0
    if snap.price_ma_short > 0:
        short_pos = (snap.price_now - snap.price_ma_short) / snap.price_ma_short * 100.0

    long_pos = 0.0
    if snap.price_ma_long > 0:
        long_pos = (snap.price_now - snap.price_ma_long) / snap.price_ma_long * 100.0

    combined = short_pos * 0.50 + long_pos * 0.50
    score = 50.0 + combined * 5.0

    return max(0.0, min(100.0, score))
