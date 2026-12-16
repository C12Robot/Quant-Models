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

## 4. C1 test: mechanical scaling vs overreaction

Backtest rerun at 0 bp with trade logging: **8,081 round trips, 40.9% converged** (closed by zero-crossing; the rest were force-closed at period end). Metrics are averaged by entry month and tested on that monthly series with Newey-West SEs (6 lags).

- Trades per pair-month = trades entered / (20 × live portfolios)
- Vol-scaled return = trade gross return / formation-period spread SD
- Convergence rate = share of trades closed by zero-crossing

|Definition|Metric|High-vol|Low-vol|Difference (t)|
|---|---|---|---|---|
|Median (primary)|Trades per pair-month|0.215|0.196|+0.019 (2.46)|
|Median (primary)|Vol-scaled return|0.115|0.072|+0.044 (0.33)|
|Median (primary)|Convergence rate|41.1%|40.4%|+0.7 pp (0.42)|
|VIX > 20|Trades per pair-month|0.201|0.206|−0.005 (−0.52)|
|VIX > 20|Vol-scaled return|0.319|−0.036|+0.355 (2.58)|
|VIX > 20|Convergence rate|41.1%|40.5%|+0.6 pp (0.31)|
|Top tercile|Trades per pair-month|0.222|0.196|+0.026 (2.77)|
|Top tercile|Vol-scaled return|0.147|0.064|+0.082 (0.62)|
|Top tercile|Convergence rate|41.9%|40.1%|+1.8 pp (1.15)|

**Relative definitions (median, tercile):** significantly more trades in high-vol months, with no better return per trade or convergence. This is the mechanical (C1) pattern: nervous months produce more 2-SD triggers but no extra edge, consistent with the absence of a return gap in Section 2.

**VIX > 20:** the same trading frequency in both regimes (confirming the equal-turnover observation in Section 6), and a significantly higher vol-scaled return per trade in stressed months, but no difference in convergence rate. Stressed-market trades earn more per trade without converging more often.

**Against the pre-registered decision rule:**

|Definition|C1 rejected?|Note|
|---|---|---|
|Median (primary)|No|H1 had already failed; there was no return gap for C1 to explain|
|VIX > 20|Partly: on return per trade, not on convergence|Contaminated definition; hypothesis-generating only|
|Top tercile|No|Mechanical pattern|

**Strategy-level fact:** only 40.9% of trades converge within the 6-month window. The majority are force-closed at period end, which weakens the strategy's core premise that spreads close, independent of any regime.

---

## 5. Rolling Sharpe: has the edge decayed?

Descriptive diagnostic (Eden's statistical layer), logged in the Deviations section before running. A 36-month rolling Sharpe (annualised) on the replication's monthly series, Dec 2003 – Jun 2026. Script: `src/rolling_sharpe.py`; plot: `results/rolling_sharpe_36m.png`.

|Cost|Min|Max|Latest|Share of windows positive|
|---|---|---|---|---|
|0 bp|−0.69|1.53|−0.06|74%|
|50 bp|−0.93|1.23|−0.42|51%|

- **No secular decay.** Gross peaks are similar in height across eras (about 1.5 in 2004, 1.3 in 2011, 1.3 in 2025). Steady arbitrage-driven decay would show successively lower peaks.
- **Episodic.** Strong periods (2004–06, 2009–12, 2020–25) alternate with flat or negative ones (2007–08, 2013–19, 2026). The 2009–12 peak covers the post-crisis rebound, consistent with the VIX > 20 observation.
- **Costs decide viability.** Positive in 74% of 3-year windows gross, 51% at 50 bp.
- **Currently negative** at both cost levels.
- Caveat: adjacent windows share 35 of 36 months, so the curve is smooth by construction; it is a picture, not a test.

---

## 6. Observations (not yet tested)

1. **Absolute vs relative stress.** Both relative definitions fail, and the absolute one succeeds. A relative label flags mild upticks in calm eras as high-vol; VIX > 20 flags only genuinely stressed markets. This is consistent with the edge depending on the level of market stress (liquidity providers withdrawing), not on volatility rising relative to its recent baseline. It needs testing on data not yet seen.
2. **Equal turnover across regimes (VIX > 20).** The high-minus-low return gap is unchanged (0.45%) from 0 to 162 bp, implying similar trading frequency in both regimes. Confirmed directly in Section 4 (trades per pair-month t = −0.52).
3. **Larger payoff per trade without more convergence (VIX > 20).** One possible explanation, not tested and not pre-registered: in stress, spreads overshoot further, so trades that do converge pay more. Checking it (e.g. splitting returns by converged vs force-closed trades) would be exploratory and must be labelled as such.

---

## 7. Summary so far

- The edge is too small to survive transaction costs on this universe.
- It does not depend on volatility measured relative to its recent baseline (primary H1 test and top-tercile check fail; the extra trading in those regimes is mechanical).
- It has not decayed over 2004–2026; it is episodic, with similar gross peaks in each era, and is viable after realistic costs only in its strong periods. It is currently in a negative stretch.
- It may depend on absolute market stress (VIX > 20), through larger payoffs per trade rather than more trading or more frequent convergence. That definition was chosen after exploratory analysis, so this needs out-of-sample testing.

---

## 8. Still to do

- Final write-up and note to Eden
- Pending (pre-registered, descriptive): risk-compensation check, losses entering vs exiting high-vol regimes