from func9.models import Func9Snapshot


def make_snap(**kwargs) -> Func9Snapshot:
    defaults = dict(
        tx_count=1200,
        unique_wallets=400,
        holders_now=8500,
        holders_prev=8000,
        bid_depth=600_000,
        ask_depth=300_000,
        volume_now=900_000,
        volume_prev=600_000,
        price_now=0.045,
        price_ma_short=0.043,
        price_ma_long=0.040,
    )
    defaults.update(kwargs)
    return Func9Snapshot(**defaults)
