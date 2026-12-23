# Project 1 — ORB Strategy Backtest

> **Quant CV Project | Python + Pandas | SPY 5-min Data**

---

## Research Question

> _Does the Opening Range Breakout (ORB) strategy generate statistically significant alpha on SPY, and does a VIX-based regime filter improve performance?_

---

## Strategy Rules

**Asset:** SPY (SPDR S&P 500 ETF) — chosen as a liquid, free-data proxy for ES futures

**Opening Range:**

- First 15-minute window at market open (9:30–9:45 AM ET)
- Range defined wick-to-wick across the 9:30, 9:35, 9:40 candles
- High = highest High across 3 candles, Low = lowest Low

**Entry Conditions (after 9:45 AM ET):**

- Long: Close crosses above ORB High (previous candle at or below)
- Short: Close crosses below ORB Low (previous candle at or above)

**Trade Management:**

- Take Profit: +$2.00 per share
- Stop Loss: -$1.00 per share
- Risk-Reward: 1:2
- Max 3 trades per day (longs + shorts combined)

---

## Tech Stack

|Tool|Purpose|
|---|---|
|Python + Pandas|Core backtesting engine|
|Alpaca Market Data API|SPY 5-min historical data (free, 7+ years)|
|yfinance|VIX daily historical data (free, no date limit on daily bars)|
|NumPy|Monte Carlo simulation|
|Matplotlib|Equity curve + drawdown distribution|
|python-dotenv|API key management|

---

## Results

### Full Backtest (8 years, 2018–2026, SPY 5-min via Alpaca)

|Metric|Value|
|---|---|
|Total Trades|4,921|
|Win Rate|24.9%|
|Total PnL|+$237.82|
|Median Max Drawdown (Monte Carlo)|-$51.57|
|Worst 5% Drawdown (Monte Carlo)|-$80.84|
|Best 5% Drawdown (Monte Carlo)|-$35.97|
|Actual Drawdown|-$59.03|

### In-Sample vs Out-of-Sample Split (80/20)

|Period|Trades|Win Rate|PnL|Sharpe|
|---|---|---|---|---|
|In-Sample (2018 – Jun 2024)|3,973|22.9%|+$143.14|0.57|
|Out-of-Sample (Jun 2024 – 2026)|948|33.3%|+$94.68|1.46|

**Finding:** Neither period is statistically significant at the 5% level. In-sample, a Sharpe of 0.57 over about 6.4 years gives a t-stat of roughly 1.4, and costs of about $0.036 per share per trade would remove all of the profit. Out-of-sample is stronger (Sharpe 1.46, t-stat roughly 1.8), but still short of significance, covers only about 19 months and excludes costs. SPY's price also rose a lot over the period, so the fixed $2/$1 levels behave differently in the two samples. This is not enough evidence of a real edge.

### Monte Carlo Simulation (1000 iterations)

Shuffled trade PnL sequence 1000 times to stress-test drawdown distribution against random trade ordering:

|Metric|Value|
|---|---|
|Median Max Drawdown|-$51.57|
|Worst 5% Drawdown|-$80.84|
|Best 5% Drawdown|-$35.97|
|Actual Drawdown|-$59.03|

**Finding:** The actual drawdown (-$59.03) is somewhat worse than the simulated median (-$51.57) but well inside the simulated range (worst 5%: -$80.84), so the order of trades was not unusually unlucky.

### VIX Regime Filter

_Re-test pending on the 8-year dataset._ The original 60-day test (VIX threshold ≥20) showed no meaningful separation between high and low volatility regimes, but that sample only spanned VIX 15–31 with insufficient variance. The 8-year window now includes genuine high-volatility periods (2020 COVID crash, 2022 bear market) and will be re-tested for a more meaningful read on regime dependence.

**Correction (23 Dec 2026):** Earlier versions reported Sharpe ratios of 1.40 in-sample and 3.55 out-of-sample. Those were wrong: wins and losses were booked at +$5 and -$2 instead of the actual $2 target and $1 stop. After-hours bars, the 9:45 signal comparison, same-bar target/stop hits and the short-entry comparison (which looked two bars back instead of one) were also handled incorrectly. All five are fixed.

---

## Limitations

1. **VIX filter not yet re-validated on full dataset** — pending re-test with proper high/low volatility regime separation now that 2020 and 2022 volatility spikes are included in the sample.
    
2. **Single share sizing:** PnL calculated on 1 share of SPY. Real trading would use 100+ shares, amplifying both gains and drawdowns proportionally.
    
3. **No slippage or commissions:** Live trading results would be worse due to bid-ask spread and transaction costs.
    
4. **Static in/out-of-sample split:** Current validation is a single 80/20 split, not a rolling walk-forward across multiple windows. A full walk-forward analysis (train/test/slide) would provide stronger evidence of robustness.
    
5. **Fixed dollar TP/SL across 8 years:** $2/$1 TP/SL was calibrated for SPY price levels seen in recent data (~$650–750). Earlier years (2018, SPY ~$270) make the same dollar move a much larger percentage move — point values may need scaling by price level in a future iteration.
    

---

## History / Earlier Iteration (60-Day yfinance Test)

Project 1 was first built and validated end-to-end on a 60-day SPY sample via yfinance, before data was extended via Alpaca. That earlier run is documented here for completeness, since it shaped key methodology decisions (TP/SL calibration, VIX filter logic, trade limit rules):

|Metric|Value (60-day baseline)|
|---|---|
|Total Trades|142|
|Win Rate|28.9%|
|Total PnL|+$30.26|
|Sharpe Ratio|1.57|
|Max Drawdown|-$40.00|

These figures predate the December 2026 PnL correction and shouldn't be relied on.

On that smaller sample, out-of-sample performance failed to generalize (win rate dropped from 31.4% to 25.0%, PnL turned negative). A 60-day sample was not sufficient to draw conclusions either way.

---

## Conclusions

After correcting the PnL and signal errors, ORB on SPY with fixed $2/$1 levels shows a small profit in both periods, but neither is statistically significant at the 5% level, and costs aren't included. The in-sample profit would not survive realistic costs. The next steps are adding costs, scaling the target and stop to price, and re-testing the VIX filter.

**Next steps:**

- Re-test VIX regime filter on full 8-year dataset (high-volatility periods now available)
- Implement rolling walk-forward analysis across multiple windows
- Add slippage and commission estimates to PnL
- Test on ES futures with proper point values
- Investigate scaling TP/SL by price level given SPY's price range across 2018–2026

---

## Key Code

The full backtest, from data pull to Monte Carlo, is in [orb_backtest.py](orb_backtest.py).

The trade execution code replaced the original nested `iterrows()` approach (one loop per signal, scanning forward candle-by-candle) with one loop over trading days (~2000) instead of one loop per signal (~4900), using vectorized boolean operations (`idxmax()` on a boolean Series) to find the first TP/SL hit instead of iterating candle by candle.

---

## Charts

**Equity Curve (2018–2026):**
![Equity curve of cumulative PnL, 2018–2026](Project1_equity_curve_v2.png)

**Monte Carlo Drawdown Distribution:**
![Distribution of max drawdown across 1,000 Monte Carlo shuffles](Project1_montecarlo_max_drawdown_distribution_curve_v2.png)

---

## What This Project Demonstrates

- End-to-end quantitative research workflow: hypothesis → data → backtest → validation → findings
- Migrating a backtest from a 60-day free data source to a multi-year provider when initial results were inconclusive
- Vectorizing a row-by-row backtest loop for an 8-year dataset (performance engineering, not just strategy logic)
- Proper use of in-sample/out-of-sample split to avoid overfitting
- Monte Carlo stress testing for drawdown risk assessment
- Intellectual honesty in documenting limitations, reversed findings, and what's still pending
- Python/Pandas backtesting without relying on pre-built frameworks