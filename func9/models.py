from dataclasses import dataclass
from enum import Enum


class Func9State(str, Enum):
    VOID     = "VOID"
    LATENT   = "LATENT"
    BUILDING = "BUILDING"
    SURGING  = "SURGING"
    APEX     = "APEX"


class SignalBias(str, Enum):
    BULLISH = "BULLISH"
    BEARISH = "BEARISH"
    NEUTRAL = "NEUTRAL"


@dataclass
class Func9Snapshot:
    tx_count: int           # total transactions in measurement window
    unique_wallets: int     # unique active wallet addresses
    holders_now: int        # current holder count
    holders_prev: int       # holder count in previous period
    bid_depth: float        # bid-side liquidity depth in USD
    ask_depth: float        # ask-side liquidity depth in USD
    volume_now: float       # current period volume in USD
    volume_prev: float      # previous period volume in USD
    price_now: float        # current price
    price_ma_short: float   # short-window price moving average
    price_ma_long: float    # long-window price moving average


@dataclass
class Func9Analysis:
    func9_index: float
    state: Func9State
    bias: SignalBias
    strength: float

    tx_density: float
    holder_momentum: float
    liquidity_pressure: float
    price_function: float
    activity_decay: float
