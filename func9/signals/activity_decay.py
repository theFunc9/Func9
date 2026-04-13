from func9.models import Func9Snapshot


def calculate(snap: Func9Snapshot) -> float:
    """
    Activity decay: is volume accelerating or decelerating?
    ratio = volume_now / volume_prev (capped at 4.0)
    Ratio > 1.0 means acceleration → score above 50.
    score = clamp(50 + (ratio - 1.0) * 40)
    """
    if snap.volume_prev == 0:
        return 50.0

    ratio = min(snap.volume_now / snap.volume_prev, 4.0)
    score = 50.0 + (ratio - 1.0) * 40.0

    return max(0.0, min(100.0, score))
