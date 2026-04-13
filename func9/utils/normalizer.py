from typing import Dict


def clamp(value: float, lo: float = 0.0, hi: float = 100.0) -> float:
    return max(lo, min(hi, value))


def weighted_average(scores: Dict[str, float], weights: Dict[str, float]) -> float:
    # clamp each signal before aggregation
    total = sum(clamp(scores[k]) * w for k, w in weights.items())
    return clamp(total)


def signal_alignment(scores: Dict[str, float], threshold: float = 60.0) -> float:
    """Fraction of signals above threshold — measures directional agreement."""
    if not scores:
        return 0.0
    high = sum(1 for v in scores.values() if v >= threshold)
    return high / len(scores)


def func9_level(index: float) -> str:
    if index >= 80.0:
        return "APEX"
    elif index >= 60.0:
        return "SURGING"
    elif index >= 40.0:
        return "BUILDING"
    elif index >= 20.0:
        return "LATENT"
    return "VOID"
