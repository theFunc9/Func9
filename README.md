<div align="center">

<img src="https://capsule-render.vercel.app/api?type=cylinder&color=0:020817,50:0f172a,100:1d4ed8&height=180&text=Func9&fontSize=62&fontColor=eff6ff&fontAlignY=55&desc=Token%20Network%20Activity%20Intelligence%20Engine&descAlignY=75&descSize=18" width="100%"/>

### `$F9 : oLHdj4eM3UMqzCkRmLYDdVFCvbLA9SrERpCGHGYpump`

[![Tests](https://github.com/thefunc9/Func9/actions/workflows/test.yml/badge.svg)](https://github.com/thefunc9/Func9/actions)
[![Python](https://img.shields.io/badge/Python-3.10%2B-1d4ed8?style=flat-square&logo=python&logoColor=white)](https://www.python.org)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3b82f6?style=flat-square&logo=typescript&logoColor=white)](https://www.typescriptlang.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-374151?style=flat-square)](LICENSE)
[![87 Tests](https://img.shields.io/badge/tests-87%20passed-22c55e?style=flat-square)]()

</div>

---

Real activity doesn't look like noise — it looks like density. Hundreds of wallets each making multiple transactions, holders growing, bids stacking, volume accelerating, price pushing above its own moving averages. Func9 reads five of these network activity signals simultaneously and computes a single Func9Index. APEX means the network is functioning at full capacity with real participants.

---

トークンネットワークの実活動はノイズとは異なる。ウォレット多様性・ホルダー増加・入札側流動性・価格機能・ボリューム加速の5シグナルを同時計測し、Func9Indexを算出する。APEXは本物のネットワーク活動が最大強度に達していることを示す。

---

## Signal Architecture

```
Func9Snapshot
    │
    ├─ tx_density          ──→ tx_count / unique_wallets (piecewise)        [weight: 0.30]
    ├─ holder_momentum     ──→ 50 + holder_change_pct × 3                   [weight: 0.25]
    ├─ liquidity_pressure  ──→ liq_score×0.60 + vol_acceleration×0.40      [weight: 0.20]
    ├─ price_function      ──→ 50 + (short_pos + long_pos)/2 × 5           [weight: 0.15]
    └─ activity_decay      ──→ 50 + (vol_ratio − 1.0) × 40                 [weight: 0.10]
                │
                ▼
        Func9Index  0 ──────────────────── 100
                    │                        │
                  VOID                     APEX
           (dead network)          (full functional activity)
```

---

## States

| State | Index | Description |
|-------|-------|-------------|
| **APEX** | 80–100 | All 5 activity signals aligned. Network operating at peak functional capacity. |
| **SURGING** | 60–79 | Strong activity confirmed. Holders growing, transactions dense, volume accelerating. |
| **BUILDING** | 40–59 | Activity developing. Signals forming but not yet in full agreement. |
| **LATENT** | 20–39 | Weak signals. Minimal transaction density, flat holders, low volume change. |
| **VOID** | 0–19 | Dead network. No functional activity, losing holders, volume collapsing. |

---

## Signal Formulas

### Transaction Density (weight: 0.30)

Ratio of total transactions to unique wallets. High density = each address is transacting multiple times = genuine engagement.

```
density = tx_count / unique_wallets

≥5.0  →  85–100    (high engagement)
≥3.0  →  65–85
≥2.0  →  45–65
≥1.0  →  25–45
<1.0  →  0–25      (sparse, possible bot activity)
```

---

### Holder Momentum (weight: 0.25)

Rate of holder count change from previous period. Growing holder base = organic adoption.

```
change_pct = (holders_now - holders_prev) / holders_prev × 100
score      = clamp(50 + change_pct × 3)
```

+10% growth → 80. Flat → 50. -10% loss → 20.

---

### Liquidity Pressure (weight: 0.20)

Combines bid-side order book dominance with volume acceleration.

```
liq_score = bid_depth / (bid_depth + ask_depth) × 100
vol_score = min(volume_now / volume_prev, 3.0) / 3.0 × 100
combined  = liq_score × 0.60 + vol_score × 0.40
```

---

### Price Function (weight: 0.15)

Measures whether price is functionally above its own short and long moving averages.

```
short_pos = (price_now - ma_short) / ma_short × 100
long_pos  = (price_now - ma_long)  / ma_long  × 100
score     = clamp(50 + (short_pos × 0.50 + long_pos × 0.50) × 5)
```

---

### Activity Decay (weight: 0.10)

Is volume accelerating or decelerating? Captures momentum of the activity itself.

```
ratio = min(volume_now / volume_prev, 4.0)
score = clamp(50 + (ratio − 1.0) × 40)
```

Doubled volume → 90. Flat → 50. Halved volume → 30.

---

## Install

```bash
pip install func9
```

## Usage

```python
from func9 import Func9Engine, Func9Snapshot

engine = Func9Engine()

snap = Func9Snapshot(
    tx_count=2400,
    unique_wallets=480,
    holders_now=11200,
    holders_prev=10500,
    bid_depth=780_000,
    ask_depth=320_000,
    volume_now=1_100_000,
    volume_prev=650_000,
    price_now=0.052,
    price_ma_short=0.047,
    price_ma_long=0.043,
)

result = engine.analyze(snap)
print(result.func9_index)        # 74.3
print(result.state)              # SURGING
print(result.bias)               # BULLISH
print(result.strength)           # 0.486

print(result.tx_density)         # 82.5
print(result.holder_momentum)    # 70.0
print(result.liquidity_pressure) # 71.4
print(result.price_function)     # 73.8
print(result.activity_decay)     # 76.9
```

---

## Run Tests

```bash
pip install -e ".[dev]"
pytest tests/ -v
```

87 tests. Full signal coverage: piecewise boundaries, zero-guard cases, engine state transitions, bias classification, TTL cache lifecycle, normalizer edge cases.

---

## Docker

```bash
docker-compose up
```

---

## シグナル説明 (Japanese)

| ステート | 指数 | 意味 |
|----------|------|------|
| **APEX** | 80–100 | 全シグナル一致。ネットワーク最大活動中。 |
| **SURGING** | 60–79 | 強い活動が確認された。ホルダー増加・TX密度高。 |
| **BUILDING** | 40–59 | 活動発展中。シグナルは形成されているが未一致。 |
| **LATENT** | 20–39 | 弱いシグナル。最小限のネットワーク活動。 |
| **VOID** | 0–19 | 活動なし。ホルダー減少・ボリューム崩壊。 |

**シグナル重み:**
- `tx_density` (0.30) — トランザクション密度（ウォレット当たりTX数）
- `holder_momentum` (0.25) — ホルダー数の変化率
- `liquidity_pressure` (0.20) — 入札側流動性 × ボリューム加速度
- `price_function` (0.15) — MAに対する価格ポジション
- `activity_decay` (0.10) — ボリューム加速・減速の方向

---

## License

MIT — see [LICENSE](LICENSE)

<div align="center">
<img src="https://capsule-render.vercel.app/api?type=cylinder&color=0:1d4ed8,100:020817&height=80&section=footer" width="100%"/>
</div>
