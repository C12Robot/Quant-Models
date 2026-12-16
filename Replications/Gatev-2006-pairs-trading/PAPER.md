# Is the Pairs Trading Edge a Volatility Phenomenon? A Pre-Registered Test on US Large Caps, 2001–2026

Aryan Chirawdiya · December 2026

Pre-registration: [`extension/HYPOTHESIS.md`](https://claude.ai/chat/extension/HYPOTHESIS.md) · Working results: [`extension/FINDINGS.md`](https://claude.ai/chat/extension/FINDINGS.md) · Replication: [`replication/`](https://claude.ai/chat/replication/)

---

## Abstract

I replicate the distance-method pairs trading strategy of Gatev, Goetzmann & Rouwenhorst (2006) on 50 US large caps from 2001 to 2026, and test a pre-registered hypothesis: that its returns are concentrated in high-volatility months because investors overreact to firm-specific news and liquidity providers withdraw under stress. Before costs the strategy earns 1.48% a year (t = 1.82); the edge is zero at 50 bp per round trip and significantly negative at the paper's 162 bp estimate. Under the pre-registered volatility definition (VIX above its trailing one-year median), returns do not differ between regimes (t = 0.65), and the extra trading in high-volatility months is mechanical, with no improvement in return per trade. Under an absolute threshold (VIX > 20), high-volatility months earn 0.45% more per month (t = 3.04) with the same trading frequency, through larger payoffs per trade rather than more frequent convergence; this threshold was chosen after exploratory analysis, so the result is hypothesis-generating only. A 36-month rolling Sharpe shows no secular decay: the edge is episodic, with similar gross peaks across eras, and only 41% of trades converge within the six-month window.

---

## 1. Introduction

Gatev et al. (2006) document that pairs of stocks whose normalised prices moved closely together over a year tend to reconverge after diverging, earning about 11% a year on CRSP data from 1962 to 2002. They also report that profits fell sharply after 1989 and cluster in particular periods.

This study asks a narrower question than "does pairs trading still work?": **when it works, why?** Following a framework for testing edge decay suggested by a practitioner, I:

1. state a hypothesis and its economic reason before running any test;
2. test the phenomenon the strategy bets on (convergence), not only its P&L;
3. classify the edge as structural or as participant over/under-reaction;
4. state and test a counter-hypothesis;
5. examine whether the edge has decayed over time.

The hypothesis, economic reason, counter-hypotheses, regime definitions, significance level and cost levels were committed to the repository before any extension code ran. Two details not fixed in advance (Newey-West lag length and the choice of gross returns for the primary test) were logged before the main test was run.

---

## 2. Data

- **Universe:** 50 liquid US large caps, fixed in advance. Every stock is a survivor; delisted stocks are unavailable from free data.
- **Prices:** daily auto-adjusted closes from Yahoo Finance, January 2000 – June 2026.
- **Volatility:** daily VIX closes from the same source.
- **Sample:** 306 non-overlapping months of strategy returns, January 2001 – June 2026; 8,081 completed round trips.

---

## 3. Method

### 3.1 Strategy (replication)

- **Formation (12 months):** normalise prices to the first day of the window; rank all 1,225 pairs by the sum of squared deviations between normalised prices; select the 20 closest pairs and record each pair's spread standard deviation.
- **Trading (6 months):** open a position when the spread exceeds 2 formation-period standard deviations (long the loser, short the winner); close when prices cross; force-close any position still open at period end. Signals execute the next day.
- **Aggregation:** a new portfolio starts every month, so up to six run at once. Each month's return is the average across live portfolios (committed capital: all 20 pairs, traded or not), as in the original paper.
- **Costs:** half a round trip charged per position change; results at 0, 50 and 162 bp per round trip.

### 3.2 Volatility regimes

Each month is labelled from the VIX at the **prior** month-end, so no information from within the month is used.

- **Primary:** high-vol if VIX > its trailing 252-trading-day median. Chosen because it adapts to shifting baseline volatility and avoids a threshold seen in earlier exploratory work.
- **Robustness (pre-registered):** VIX > 20; VIX in the top tercile of its trailing 252-day range.

### 3.3 Tests

- **H1 (overreaction):** monthly returns are positive in high-vol months and indistinguishable from zero in low-vol months. Estimated by regressing monthly returns on regime dummies; the high-minus-low difference is the slope on a high-vol dummy with a constant.
- **C1 (mechanical scaling):** higher high-vol returns arise because wider spread swings trigger more trades, not because each trade carries more edge. Distinguished from H1 by three trade-level metrics averaged by entry month: trades per pair-month; vol-scaled return per trade (trade return ÷ formation spread SD); and convergence rate (share of trades closed by price crossing rather than at period end). H1 predicts higher vol-scaled return and convergence in high-vol months; C1 predicts no difference.
- **Inference:** Newey-West standard errors with 6 lags throughout, since overlapping portfolios make adjacent months correlated. α = 0.05.
- **Decay:** a 36-month rolling annualised Sharpe at 0 and 50 bp (descriptive).

---

## 4. Results

### 4.1 Replication

|Cost per round trip|Annualised|Mean monthly|t-stat|Sharpe|Growth of $1|
|---|---|---|---|---|---|
|0 bp|+1.48%|+0.12%|1.82|0.36|1.42|
|50 bp|+0.26%|+0.02%|0.32|0.06|1.05|
|162 bp|−2.43%|−0.21%|−3.05|−0.60|0.52|

The gross edge is small and not significant at 5%. It is zero at 50 bp and significantly negative at 162 bp. Modern large-cap costs are likely well below 162 bp, but the edge is already gone at 50 bp, so the conclusion holds across any plausible cost level.

### 4.2 H1: regime test

Gross (0 bp) returns, Newey-West t-statistics in parentheses.

|Definition|High-vol months|Low-vol months|High-vol mean|Low-vol mean|Difference|
|---|---|---|---|---|---|
|Median (primary)|137|169|+0.17% (1.33)|+0.08% (1.18)|+0.09% (0.65)|
|Top tercile|100|206|+0.17% (1.16)|+0.10% (1.45)|+0.07% (0.48)|
|VIX > 20|109|197|+0.41% (3.01)|−0.04% (−0.55)|+0.45% (3.04)|

**H1 is not supported under the primary definition**, nor under the top-tercile check. It holds under VIX > 20, where the 0.45% monthly difference is unchanged at every cost level (t ≈ 3.0 at 0, 50 and 162 bp).

### 4.3 C1: mechanical scaling vs overreaction

|Definition|Trades per pair-month: diff (t)|Vol-scaled return: diff (t)|Convergence rate: diff (t)|
|---|---|---|---|
|Median (primary)|+0.019 (2.46)|+0.044 (0.33)|+0.7 pp (0.42)|
|Top tercile|+0.026 (2.77)|+0.082 (0.62)|+1.8 pp (1.15)|
|VIX > 20|−0.005 (−0.52)|+0.355 (2.58)|+0.6 pp (0.31)|

- **Relative definitions:** significantly more trading in high-vol months, with no better return per trade or convergence. This is the mechanical pattern, and it explains why no return gap appears under these definitions.
- **VIX > 20:** the same trading frequency in both regimes, and a significantly higher vol-scaled return per trade in stressed months, but no difference in convergence. Stressed-market trades earn more without converging more often.
- **Overall:** only 40.9% of trades converge within six months; the majority are force-closed at period end.

### 4.4 Decay

|Cost|Min|Max|Latest (Jun 2026)|Share of 36-month windows positive|
|---|---|---|---|---|
|0 bp|−0.69|1.53|−0.06|74%|
|50 bp|−0.93|1.23|−0.42|51%|

Gross rolling-Sharpe peaks are similar across eras (about 1.5 in 2004, 1.3 in 2011 and 1.3 in 2025). There is no secular decline. Strong periods (2004–06, 2009–12, 2020–25) alternate with flat or negative ones (2007–08, 2013–19, 2026). Adjacent windows share 35 of 36 months, so this is a descriptive picture, not a test.

---

## 5. Discussion

**Classifying the edge.** The relative-volatility results point to a mechanical effect: more triggers, no more edge. Under VIX > 20 the pattern differs in kind. Trading frequency is unchanged while return per trade rises, which is what a participant-reaction story predicts: in genuinely stressed markets, spreads overshoot further and absorbing that overshoot pays more (Nagel, 2012). The contrast between relative and absolute definitions suggests that what matters is the **level** of market stress, not volatility rising relative to its recent baseline. A relative label flags mild upticks in calm eras; an absolute threshold isolates the episodes in which liquidity providers withdraw.

**What does not fit.** The overreaction story also predicts more frequent convergence in stress, and that does not appear. One untested possibility is that stress raises the size of reversals without changing how often they complete within six months.

**Decay.** On this universe the edge has not decayed; it was never large. It is episodic, and in good periods large enough to survive realistic costs. This is consistent with Gatev et al.'s observation that profits cluster in particular periods, and it differs from the simple account that arbitrage capital has competed the strategy away.

**Weight of evidence.** The only statistically supportive results (VIX > 20) come from a threshold chosen after exploratory analysis and flagged as contaminated before testing. They should be read as a hypothesis for out-of-sample testing, not as a finding.

---

## 6. Limitations

- **Survivorship:** the universe contains only stocks that exist today. Stocks that crashed and were delisted are missing, which plausibly overstates crisis-period reversion, the very effect under study. This cannot be tested with free data.
- **Universe size:** 1,225 candidate pairs vs ~12.5 million in the original. The selected pairs are far looser, and utilities (71% of the paper's top pairs) are almost absent.
- **Cost model:** a flat charge per position change, ignoring borrow fees and market impact; 162 bp is a historical estimate.
- **Return construction:** pair returns are averaged daily (equivalent to daily rebalancing); the paper compounds each pair over the period. Employed-capital returns are not reported.
- **Regime timing:** labels use the prior month-end, so a sudden shock (e.g. September 2008) is only recognised a month later.
- **Pending:** the pre-registered risk-compensation check (whether losses cluster as markets enter stress) has not yet been run.

---

## 7. Conclusion

On 50 US large caps from 2001 to 2026, the distance-method pairs strategy earns a small gross return that does not survive realistic transaction costs. The pre-registered hypothesis that its returns concentrate in high-volatility months is not supported when volatility is measured relative to its recent baseline; the extra activity in such months is mechanical. An absolute stress threshold produces the predicted pattern, through larger payoffs per trade rather than more trading or more frequent convergence, but that threshold was not chosen independently of the data. The edge shows no secular decay; it is episodic. The natural next test is the absolute-stress hypothesis on a sample this study has not touched: a survivorship-free universe, or data outside 2001–2026.

---

## References

- De Bondt, W. F. M., & Thaler, R. (1985). Does the stock market overreact? _Journal of Finance_, 40(3), 793–805.
- Gatev, E., Goetzmann, W. N., & Rouwenhorst, K. G. (2006). Pairs trading: Performance of a relative-value arbitrage rule. _Review of Financial Studies_, 19(3), 797–827.
- Jegadeesh, N. (1990). Evidence of predictable behavior of security returns. _Journal of Finance_, 45(3), 881–898.
- Jegadeesh, N., & Titman, S. (1993). Returns to buying winners and selling losers: Implications for stock market efficiency. _Journal of Finance_, 48(1), 65–91.
- Nagel, S. (2012). Evaporating liquidity. _Review of Financial Studies_, 25(7), 2005–2039.
- Newey, W. K., & West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. _Econometrica_, 55(3), 703–708.