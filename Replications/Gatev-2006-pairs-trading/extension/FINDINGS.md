# Findings so far

Working record of results, in the order they were produced. Pre-registered plan: [`HYPOTHESIS.md`](https://claude.ai/chat/HYPOTHESIS.md). This is not the final write-up.

Sample: 306 non-overlapping months, Jan 2001 – Jun 2026, 50 US large caps (survivor-only). All t-stats in Sections 2–3 use Newey-West standard errors (6 lags).

---

## 1. Replication baseline (before any regime split)

Source: [`../replication/`](https://claude.ai/replication/), monthly aggregation as in Gatev (2006); plain t-stats.

|Cost per round trip|Annualised|Mean monthly|t-stat|Sharpe|Growth of $1|
|---|---|---|---|---|---|
|0 bp|+1.48%|+0.12%|1.82|0.36|1.42|
|50 bp|+0.26%|+0.02%|0.32|0.06|1.05|
|162 bp|−2.43%|−0.21%|−3.05|−0.60|0.52|

- Before costs, a small positive return that is not significant at 5%.
- At 50 bp the edge is zero; at the paper's 162 bp it is significantly negative.
- Modern large-cap costs are plausibly far below 162 bp, but the edge is already gone at 50 bp.

---

## 2. H1 primary test: trailing-median regime

**H1:** returns are positive in high-vol months and indistinguishable from zero in low-vol months.  
**Primary definition:** high-vol if VIX at the prior month-end > its trailing 252-day median.  
**Primary test:** gross (0 bp) returns, set in the Deviations log before this test was run.

|Cost|High-vol mean (t)|Low-vol mean (t)|Difference (t)|
|---|---|---|---|
|0 bp|+0.17% (1.33)|+0.08% (1.18)|+0.09% (0.65)|
|50 bp|+0.07% (0.52)|−0.02% (−0.23)|+0.08% (0.59)|
|162 bp|−0.17% (−1.29)|−0.23% (−3.40)|+0.06% (0.45)|

n = 137 high-vol, 169 low-vol months.

**Result: H1 not supported.** The high-vol mean is not significant, and the gap between regimes is indistinguishable from zero (t = 0.65). At 162 bp, low-vol months lose money significantly (t = −3.40): with no edge, costs dominate.

---

## 3. Pre-registered robustness checks

Reported regardless of outcome, as committed in `HYPOTHESIS.md`.

### VIX > 20 (absolute level)

|Cost|High-vol mean (t)|Low-vol mean (t)|Difference (t)|
|---|---|---|---|
|0 bp|+0.41% (3.01)|−0.04% (−0.55)|+0.45% (3.04)|
|50 bp|+0.31% (2.27)|−0.14% (−1.99)|+0.45% (3.03)|
|162 bp|+0.09% (0.63)|−0.37% (−5.19)|+0.45% (3.02)|

n = 109 high-vol, 197 low-vol months. All three H1 conditions hold at 0 bp.

### Top tercile (relative to trailing 252 days)

|Cost|High-vol mean (t)|Low-vol mean (t)|Difference (t)|
|---|---|---|---|
|0 bp|+0.17% (1.16)|+0.10% (1.45)|+0.07% (0.48)|
|50 bp|+0.06% (0.42)|+0.00% (0.03)|+0.06% (0.40)|
|162 bp|−0.18% (−1.25)|−0.22% (−3.11)|+0.03% (0.22)|

n = 100 high-vol, 206 low-vol months. H1 not supported.

### Summary

|Definition|Type|H1 supported at 0 bp?|
|---|---|---|
|Trailing median (primary)|Relative|No|
|Top tercile|Relative|No|
|VIX > 20|Absolute|Yes (t_diff = 3.04)|

**Caveat:** the VIX > 20 threshold was chosen after viewing exploratory results (the earlier VIX filter). `HYPOTHESIS.md` flagged it as contaminated before testing. Its result is therefore hypothesis-generating, not confirmatory.

---

## 4. Observations (not yet tested)

1. **Absolute vs relative stress.** Both relative definitions fail, and the absolute one succeeds. A relative label flags mild upticks in calm eras as high-vol; VIX > 20 flags only genuinely stressed markets. This is consistent with the edge depending on the level of market stress (liquidity providers withdrawing), not on volatility rising relative to its recent baseline. It needs testing on data not yet seen.
2. **Equal turnover across regimes (VIX > 20).** The high-minus-low gap is unchanged (0.45%) from 0 to 162 bp. Costs scale with the number of trades, so a constant gap implies similar trading frequency in both regimes: stressed months earn more per trade, not through more trades. This argues against C1 (mechanical scaling), which predicts more trading in high vol. Under the median definition the gap does shrink with costs (0.09% → 0.06%), so this holds only for the absolute definition. To be confirmed directly by the C1 test (trade counts, vol-scaled return per trade, convergence rate).

---

## 5. Still to do

- C1 test: trades per pair-month, vol-scaled return per trade and convergence rate, by regime
- Risk-compensation check (descriptive): losses entering vs exiting high-vol regimes
- Final write-up and note to Eden