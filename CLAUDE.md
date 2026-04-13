# Func9 — Project Context

## What is this

Token Network Activity Intelligence Engine. Measures real functional on-chain activity across 5 signals, producing a single Func9Index (0–100) and state classification.

## Stack

- **Python 3.10+** — core engine, 87 tests
- **TypeScript** — React dashboard with recharts

## Package

`pip install func9` → `from func9 import Func9Engine, Func9Snapshot`

## Signals

| Signal | Weight | Formula |
|--------|--------|---------|
| tx_density | 0.30 | tx_count / unique_wallets (piecewise) |
| holder_momentum | 0.25 | 50 + change_pct * 3 |
| liquidity_pressure | 0.20 | liq_score*0.60 + vol_score*0.40 |
| price_function | 0.15 | 50 + (short_pos*0.50 + long_pos*0.50)*5 |
| activity_decay | 0.10 | 50 + (vol_ratio-1.0)*40 |

## States

VOID (0-19) → LATENT (20-39) → BUILDING (40-59) → SURGING (60-79) → APEX (80-100)

## Bias

holder_momentum * 0.60 + liquidity_pressure * 0.40
- ≥55 → BULLISH
- ≤45 → BEARISH
- else → NEUTRAL
