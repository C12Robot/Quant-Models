# Jegadeesh & Titman (1993) — Returns to Buying Winners and Selling Losers

Independently implemented from the original methodology; results compared against the paper's published Table I.

**Paper:** Jegadeesh, N. and Titman, S. (1993). _Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency._ Journal of Finance, 48(1), 65–91.

**Status:** Methodology fully implemented. The paper's effect does **not** reproduce in this universe and period; the divergence is analysed below.

---

## The paper's claim

Rank stocks on their returns over the past J months, buy the top decile (winners) and sell the bottom decile (losers), and hold for K months. Across J, K ∈ {3, 6, 9, 12}, all 16 zero-cost strategies earn positive returns on NYSE/AMEX data for 1965–1989; all but one are statistically significant. The 6-month/6-month strategy earns about 0.95%/month (t = 3.07), or about 12% per year compounded. The profits are not explained by systematic risk or lead-lag effects, and are consistent with delayed reaction to firm-specific information.

## What I built

Python/pandas implementation of the full construction:

- **Universe:** current S&P 500 constituents (503 tickers; `datasets/s-and-p-500-companies` list). Daily adjusted closes from yfinance, 1999–2025, resampled to month-end.
- **Ranking:** J-month past return per stock (`pct_change(periods=J)` on monthly prices), cross-sectional deciles via `qcut`, about 38 stocks per decile. Stocks are ranked only if they have a valid J-month history on that date.
- **Portfolios:** equal-weighted winners minus losers (decile 9 minus decile 0), held for K months, with the monthly rebalanced series as in the paper.
- **Overlapping portfolios:** in each month the strategy holds K staggered sub-portfolios (formed in months t−1, ..., t−K), so one return is observed per month. Only months in which all K sub-portfolios are live are used (307 months for J = K = 6).
- **Two variants:** contiguous formation and holding (the paper's Panel A), and a **one-month skip** between ranking and holding. The paper's Panel B skips one week; with monthly data the closest analogue is one month.
- All 16 J×K combinations for both variants.

## Results

Winners minus losers, average monthly return (t-statistic). Sample 2000–2025.

**Contiguous (no skip), compared with the paper's Panel A**

|J \ K|3|6|9|12|
|---|---|---|---|---|
|3|−0.06% (−0.17)|0.00% (0.00)|−0.04% (−0.15)|−0.11% (−0.48)|
|6|0.02% (0.04)|**−0.02% (−0.06)**|−0.13% (−0.40)|−0.21% (−0.74)|
|9|−0.07% (−0.15)|−0.20% (−0.53)|−0.27% (−0.76)|−0.30% (−0.92)|
|12|−0.30% (−0.69)|−0.36% (−0.90)|−0.38% (−1.02)|−0.30% (−0.88)|

|Paper, Panel A|3|6|9|12|
|---|---|---|---|---|
|3|0.32% (1.10)|0.58% (2.29)|0.61% (2.69)|0.69% (3.53)|
|6|0.84% (2.44)|**0.95% (3.07)**|1.02% (3.76)|0.86% (3.36)|
|9|1.09% (3.03)|1.21% (3.78)|1.05% (3.47)|0.82% (2.89)|
|12|1.31% (3.74)|1.14% (3.40)|0.93% (2.95)|0.68% (2.25)|

**One-month skip, compared with the paper's Panel B (one-week skip)**

|J \ K|3|6|9|12|
|---|---|---|---|---|
|3|0.07% (0.20)|0.04% (0.13)|0.02% (0.08)|−0.11% (−0.50)|
|6|0.03% (0.07)|0.04% (0.11)|−0.11% (−0.36)|−0.21% (−0.76)|
|9|−0.02% (−0.05)|−0.16% (−0.43)|−0.24% (−0.69)|−0.29% (−0.90)|
|12|−0.30% (−0.72)|−0.32% (−0.82)|−0.35% (−0.97)|−0.30% (−0.90)|

|Paper, Panel B|3|6|9|12|
|---|---|---|---|---|
|3|0.73% (2.61)|0.78% (3.16)|0.74% (3.36)|0.77% (4.00)|
|6|1.14% (3.37)|1.10% (3.61)|1.08% (4.01)|0.90% (3.54)|
|9|1.35% (3.85)|1.30% (4.09)|1.09% (3.67)|0.85% (3.04)|
|12|1.49% (4.28)|1.21% (3.65)|0.96% (3.09)|0.69% (2.31)|

**Headline:** the effect is not reproduced. In the contiguous variant, 14 of 16 cells are negative and none is significant; with the skip, 5 of 16 are slightly positive (all at short horizons, none significant). The paper has all 16 positive and nearly all significant. The 6-month/6-month result is −0.02%/month (t = −0.06, 307 months), against the paper's +0.95% (t = 3.07). Sub-periods are both insignificant: −0.43%/month (t = −0.50) through 2009 and +0.24%/month (t = 0.79) from 2010.

## Where the gap comes from

Splitting the 6/6 strategy into its legs shows where it breaks (monthly returns, contiguous variant):

||This replication|Paper (Table I)|
|---|---|---|
|Winners|1.89%|1.74%|
|Losers|**1.92%**|**0.79%**|
|Winners − losers|−0.02%|+0.95%|
|Equal-weighted universe|1.41%|—|

The winner leg is close to the paper's. The entire gap is the **loser leg, which earns about 1.1 percentage points per month more than in the paper**, and both legs sit above the equal-weighted universe average.

This is **consistent with survivorship bias**: the universe is today's S&P 500, so every stock in it survived and grew into the index. Past losers that went on to be delisted or removed are absent, and the losers that remain are those that recovered. Free data cannot provide delisted tickers, so this cannot be corrected here. It is evidence consistent with that explanation, not a controlled test: two other factors could also contribute: high-volatility extreme deciles carry higher arithmetic means, and 2000–2025 contains sharp rebounds (2002, 2009, 2020).

The strategy also behaves like momentum in the way the literature describes. Its worst months are Apr 2009 (−43%), Nov 2002 (−36%), Jan 2001 (−31%), Jan 2023 (−16%) and Jan 2008 (−15%), all sharp market rebounds after declines; three of the five are Januaries, matching the paper's finding that the strategy loses in January. Dropping the five worst months is not a valid adjustment and is not applied; it only shows how a few crash months absorb otherwise small positive returns.

## Divergence from the paper

- **Universe:** 503 survivor-only large caps (about 38 stocks per decile) vs all NYSE/AMEX stocks with return data (hundreds per decile).
- **Sample:** 2000–2025 vs January 1965–December 1989. Momentum was documented in 1993 and later episodes, including the 2009 crash, are in this sample.
- **Frequency:** monthly data only, so the paper's one-week skip is approximated by one month.
- **Decile size:** about 38 stocks per decile makes each portfolio noisy; the paper's deciles are an order of magnitude larger.

## Known limitations

- Survivorship bias in the universe (above); revisit condition: access to a survivorship-bias-free database (CRSP/WRDS) or a historical constituents list.
- No transaction costs; the paper reports 84.8% semiannual turnover and a 9.29%/year risk-adjusted return after 0.5% one-way costs.
- Only the paper's Section I–II results (Table I) are replicated. The Section III decomposition, size and beta subsamples, event-time returns and earnings-announcement results are not.
- Seasonality was checked on the 6/6 strategy: January is negative as in the paper, but the other monthly averages are statistically noisy (about 1.3 percentage points of standard error each) and do not reproduce the paper's April, November and December strength.

## Repository contents

```
├── README.md
├── DEVLOG.md
├── notes.md
├── data/
│   └── constituents.csv
├── src/
│   └── momentum_backtest.py
└── results/
    ├── grid_mean_skip0.csv
    ├── grid_t_skip0.csv
    ├── grid_mean_skip1.csv
    ├── grid_t_skip1.csv
    └── legs_6_6.csv
```

## How to run

```bash
pip install pandas numpy yfinance matplotlib
python src/momentum_backtest.py
```

The first run downloads prices from Yahoo Finance and caches them to `data/prices.csv`; later runs load the cache. The 16-cell grids take a few minutes. Numbers can differ slightly if the data source revises adjusted prices.