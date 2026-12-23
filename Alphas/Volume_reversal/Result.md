# Volume-Confirmed Reversal

Plan: [`HYPOTHESIS.md`]. Full log: [`LOG.md`] Run: 2026-12-23, day 1 of a 4-day cap · Platform: WorldQuant BRAIN (USA, TOP3000, delay 1)

## Final alpha (sim 3)

```
rank(-ts_sum(returns, 5)) * rank(ts_mean(volume, 5) / ts_mean(volume, 60))
```

Settings: Industry neutralization · Decay 4 · Truncation 0.08

## Verdict

- **BRAIN:** passes all 8 submission checks. **Submitted** on 2026-12-23 (Alpha ID ZYd1LRxx). BRAIN scores its own hidden OS period from 2024-01-01 after submission.
- **Pre-registered decision rule:** **fails** the out-of-sample condition. TEST fitness fell from 1.41 to 0.63, which I judge materially worse than in-sample. The rule did not quantify "materially", so this is a judgement made after seeing the result, and it is stated here rather than loosened.

## Results

|Period|Sharpe|Fitness|Turnover|Returns|Drawdown|Margin|
|---|---|---|---|---|---|---|
|TRAIN (2019–22)|1.90|1.41|32.17%|17.63%|7.47%|10.96 bp|
|TEST (2023), viewed once|1.29|0.63|31.84%|7.71%|6.85%|4.84 bp|
|Full IS (2019–23)|1.79|1.25|32.11%|15.62%|7.47%|9.73 bp|

BRAIN checks (full IS): Sharpe 1.79 > 1.25 · Fitness 1.25 > 1.0 · Turnover within 1–70% · Weight well distributed · Sub-universe Sharpe 1.42 > 0.78 · Self-correlation passes (no prior submitted alphas to compare against, so this passes by default, not on merit).

## What was tried

14 simulations: 1 control, 1 base, 9 single-angle variations, 3 combinations, all compared on TRAIN only.

|Angle|Finding|
|---|---|
|Volume filter (control vs base)|Adds value: Sharpe 1.22 → 1.61, drawdown 11.4% → 7.3%. Counter-hypothesis not supported.|
|Volume baseline|**60-day mean beats adv20** (fitness 1.07 → 1.41): genuine volume shocks stand out more against a longer normal|
|Price field|`close/vwap` worse than `returns`: removing overnight gaps removed part of the reversal|
|Neutralization|Industry best on fitness; Market adds industry risk; Subindustry smoother but lower returns|
|Decay|4 best; 0 trades too much, 10 holds stale positions|
|Volume operator|`zscore` collapses (Sharpe 0.34): negative values flip reversal into momentum on quiet stocks|
|Lookback|3–5 days works; 10 collapses. The edge lives at 3–5 days|
|Reversal operator|Cross-sectional `rank` beats `ts_rank`|
|Combinations|None beat sim 3 on fitness: extra Sharpe came from extra turnover|

## Interpretation

The volume-confirmed reversal is real in-sample and consistent with liquidity provision: reversals after unusual volume pay more than plain reversals, and the effect plays out within a few days. Two weaknesses limit confidence:

1. **Calm years are weak.** Every volume variant has a near-zero 2019 (Sharpe ≈ 0.2), and the test year is half as strong as train. The edge may depend on stress episodes, as in the pairs study.
2. **TEST is one year.** A single weak year cannot separate decay from noise. BRAIN's OS score will be the better answer.

## Open question

Whether a stress-conditioned version (scaling the signal up when market volatility is high) would fix the calm-year weakness, or whether that just fits 2020.