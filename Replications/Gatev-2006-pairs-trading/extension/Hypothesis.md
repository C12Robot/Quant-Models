

**Status:** Written and committed before any extension code is run.  
**Builds on:** `../replication/`, after its methodology fixes (non-overlapping monthly aggregation, transaction costs, committed vs employed capital).

## Disclosure

Exploratory analysis of the replication (2000–2026) was viewed before this was written. It showed returns near zero in calm years and spikes around 2008–09, along with a VIX > 20 filter result. The hypothesis below is therefore not independent of that data. It is grounded in prior literature, and its confirmatory value rests on statistics not yet computed: monthly non-overlapping returns, vol-scaled return per trade, convergence rate and cointegration.

## Hypothesis (H1)

Monthly excess returns of the distance-method strategy are positive in high-volatility months and statistically indistinguishable from zero in low-volatility months, 2000–2026.

**Test:** mean monthly return in each regime, and the difference between regimes, with Newey-West standard errors. H1 is supported if the high-vol mean is significantly positive (α = 0.05), the low-vol mean is not, and the difference is significant.

## Economic reason

The edge is a reward for absorbing temporary overreaction. Investors overreact to firm-specific news, pushing one stock in a fundamentally linked pair away from the other; because the link persists, the gap later closes (De Bondt & Thaler, 1985; Jegadeesh, 1990).

This should concentrate in high-volatility periods. In stress, overreaction is larger and liquidity providers withdraw, so spreads overshoot further and reward whoever absorbs them (Nagel, 2012). In calm periods, ample arbitrage capital closes small deviations before they reach the 2-SD entry threshold, leaving little to capture.

Note: this is a reversal effect, distinct from momentum (Jegadeesh & Titman, 1993), which reflects underreaction over 3–12 month horizons.

## Volatility regime

- **High-vol month:** VIX at the prior month-end > trailing 252-trading-day median VIX.
- **Reason:** adapts to shifting baseline volatility, uses only information available at the time, and avoids the VIX > 20 threshold, which was chosen after viewing results.
- **Robustness (reported regardless of outcome):** VIX > 20; top tercile of trailing 252-day VIX.

## Counter-hypotheses

### Primary: mechanical scaling (C1, tested)

Higher returns in high-volatility months arise mechanically, not from greater mispricing: larger spread swings trigger the 2-SD entry more often and move each position further in absolute terms. Under this view the edge per trade is unchanged across regimes; only trade frequency and size increase.

Distinguishing predictions:

|Metric|Overreaction (H1)|Mechanical (C1)|
|---|---|---|
|Trades per pair-month|Higher in high-vol|Higher in high-vol|
|Vol-scaled return per trade|Higher in high-vol|Equal across regimes|
|Convergence rate|Higher in high-vol|Equal across regimes|

Vol-scaled return per trade = trade return / formation-period spread SD. Convergence rate = share of trades closed by zero-crossing, not by period end.

**Decision rule:** if vol-scaled return per trade and convergence rate do not differ significantly between regimes, C1 is not rejected and the overreaction explanation is not supported.

### Secondary: risk compensation (descriptive)

High-volatility returns are payment for bearing crash/liquidity risk rather than capture of mispricing. Prediction: large losses cluster immediately before high-volatility gains (e.g., 2007 preceding 2008–09). Report the drawdown sequence, and returns in months entering vs exiting high-vol regimes.

### Not testable: survivorship

The survivor-only universe excludes stocks that crashed and never recovered, which likely overstates crisis-period reversion. This can't be tested with free data. It is stated as a limitation, and results are read with this bias in mind.

## Cointegration diagnostic

- Engle-Granger test on each top-20 pair's formation-period spread, every window.
- Benjamini-Hochberg correction across the pairs in each window, α = 0.05.
- Report the share of selected pairs that pass, overall and by regime.
- Diagnostic only: pair selection stays distance-based, as in the paper.

## Fixed in advance

- Significance: α = 0.05; Benjamini-Hochberg for multiple testing
- Transaction costs: 0, 50 and 162 bp per round trip, all reported
- Sample: 2000–2026, same 50-stock universe as the replication
- All results above are reported whether or not they support H1

## Deviations

Any change to this plan after code is run will be logged here, with the date and the reason.

- 2026-12-16: Newey-West lag length set to 6 (not specified in advance), chosen
  from the 6-month holding period before viewing H1 results. Primary test is on
  gross (0 bp) returns, since H1 concerns the existence of the edge; net results
  are reported alongside.
- - 2026-12-16: Added a 36-month rolling Sharpe (0 and 50 bp) as a descriptive
  decay diagnostic, following Eden's statistical-layer point. Window fixed before viewing.