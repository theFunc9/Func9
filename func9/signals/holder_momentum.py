from func9.models import Func9Snapshot


def calculate(snap: Func9Snapshot) -> float:
    """
    Holder momentum: rate of holder count change period over period.
    Growth pushes score above 50, loss pushes below 50.
    score = clamp(50 + change_pct * 3)
    """
    if snap.holders_prev == 0:
        return 50.0

    change_pct = (snap.holders_now - snap.holders_prev) / snap.holders_prev * 100.0
    score = 50.0 + change_pct * 3.0

    return max(0.0, min(100.0, score))
