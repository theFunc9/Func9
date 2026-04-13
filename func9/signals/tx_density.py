from func9.models import Func9Snapshot


def calculate(snap: Func9Snapshot) -> float:
    """
    Transaction density: tx_count / unique_wallets.
    High density = each wallet is transacting multiple times = active engagement.
    Piecewise mapping to 0-100.
    """
    if snap.unique_wallets == 0:
        return 0.0

    density = snap.tx_count / snap.unique_wallets

    if density >= 5.0:
        score = 85.0 + (min(density, 10.0) - 5.0) / 5.0 * 15.0
    elif density >= 3.0:
        score = 65.0 + (density - 3.0) / 2.0 * 20.0
    elif density >= 2.0:
        score = 45.0 + (density - 2.0) * 20.0
    elif density >= 1.0:
        score = 25.0 + (density - 1.0) * 20.0
    else:
        score = density * 25.0

    return max(0.0, min(100.0, score))
