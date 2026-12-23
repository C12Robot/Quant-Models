# Alpha: Volume-Confirmed Reversal

**Status:** Written and committed before any simulation is run.  
**Platform:** WorldQuant BRAIN  
**Time cap:** 4 days from the commit of this file. Start: ____ · Hard stop: ____  
**Follows advice from:** a quant researcher: try every angle on one alpha within 3–4 days, then keep it or drop it.

## Idea

Stocks that fell sharply over the past week on abnormally high volume tend to rebound over the following days.

## Economic reason

A sharp move on heavy volume with no lasting news is often forced or liquidity-driven selling (fund outflows, margin calls, index rebalances). Liquidity providers absorb that order imbalance and are paid for it as prices revert (Nagel, 2012; the same mechanism as short-term reversal, Jegadeesh, 1990). Volume is the filter: it separates liquidity-driven moves, which should revert, from quiet drift.

## Counter-hypothesis

High volume signals real information rather than liquidity pressure, so heavy-volume moves continue instead of reversing.

**What would show it:** the volume-conditioned alpha performs no better than plain reversal, `rank(-ts_sum(returns, 5))`, or worse. This plain-reversal baseline is run first as the control.

## Base expression

```
rank(-ts_sum(returns, 5)) * rank(ts_mean(volume, 5) / adv20)
```

Largest 5-day losers on the most unusual volume get the largest long weight; largest winners on unusual volume get the largest short weight after neutralization.

**Base settings:** Region USA · Universe TOP3000 · Delay 1 · Neutralization Industry · Decay 4 · Truncation 0.08

## Angles to try (fixed in advance)

One change at a time from the base. Any variation not on this list is logged as unplanned.

|#|Angle|Variation|
|---|---|---|
|0|Control|Plain reversal: `rank(-ts_sum(returns, 5))`, base settings|
|1|Base|Base expression, base settings|
|2|Data field|Price move: `returns` → `close / vwap - 1` style move|
|3|Data field|Volume baseline: `adv20` → `adv60`|
|4|Neutralization|Market|
|5|Neutralization|Subindustry|
|6|Decay|0|
|7|Decay|10|
|8|Operator|`rank` → `zscore` on the volume term|
|9|Operator|Lookback 5 → 3|
|10|Operator|Lookback 5 → 10|
|11|Operator|Combine with `ts_rank` instead of product|

After the planned angles, up to 3 combinations of the best individual changes may be tried, each logged.

## Pass bar (BRAIN submission checks)

Copy the exact current thresholds from the platform before the first simulation:

- Sharpe ≥ ____
- Fitness ≥ ____
- Turnover between ____ and ____
- Self-correlation < ____
- Other checks (weight concentration, sub-universe): ____

## Decision rule

- **Keep:** at least one variation passes every check, and its out-of-sample result is not materially worse than in-sample.
- **Drop:** no variation passes within the time cap. Record what was tried and the most likely reason it failed.
- The pass bar and the angle list are not changed after the first simulation.

## Deviations

Any change to this plan after the first simulation is logged here with the date and the reason.