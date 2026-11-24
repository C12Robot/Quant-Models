# Gatev, Goetzmann & Rouwenhorst (2006): Replication

Independent replication of the distance-method pairs trading strategy, following the paper's methodology only. Results are compared against the paper's published findings, with the divergence attributed.

**Paper:** Gatev, Goetzmann & Rouwenhorst (2006). _Pairs Trading: Performance of a Relative Value Arbitrage Rule._ Review of Financial Studies. [SSRN 141615](https://ssrn.com/abstract=141615)

**Scope:** This folder contains the paper's method and nothing else. Anything not in the paper (the VIX regime filter, cointegration tests, decay analysis) lives in [`../extension/`](https://claude.ai/extension/).

**Status:** Core methodology implemented. Methodology fixes in progress: monthly return aggregation, transaction costs, committed vs employed capital (see Known limitations).

---

## The paper's claim

Rank all stock pairs by the sum of squared deviations between normalized price paths over a 12-month formation window. Trade the closest pairs for 6 months, entering when the spread exceeds 2 formation-period standard deviations (long the loser, short the winner) and exiting when prices cross. On CRSP data 1962–2002, the top 20 pairs earned ~11% annualised excess return: market-neutral, robust to transaction costs, and not explained by simple mean reversion.

## What I built

A Python/pandas implementation of the methodology:

- **Universe:** 50 hardcoded liquid US large caps (see Known limitations for why)
- **Data:** yfinance daily closes, 2000–2026, auto-adjusted
- **Formation:** 12 months. Prices are normalized to the formation window's first row, and formation and trading periods share that base so the SD thresholds stay on one scale. Pairs are ranked by minimum sum of squared spread deviations via exhaustive `itertools.combinations`; the top 20 are selected; pairs with <100 overlapping days are excluded.
- **Trading:** 6 months. Enter at ±2 formation-period SD, exit at the spread's zero-crossing. Positions are lagged one day to remove same-day lookahead.
- **Rolling:** a new window starts each month, 2000–2026. Only windows whose full 18 months fit inside the available data are run (rule fixed before running).

## Results

|Windows|Annualised return|Sharpe*|
|---|---|---|
|300|+1.43%|0.25|

*The Sharpe is computed on overlapping 6-month windows rolled monthly (adjacent windows share 5 of 6 months), so it is inflated relative to Gatev's non-overlapping monthly aggregation. It is reported for internal comparison, not as a headline statistic.

Per-window returns spike around 2008–2009, consistent with the paper's sub-period finding that pairs profits concentrate in volatile eras. A conditional test of this (VIX regime filter) is in [`../extension/`](https://claude.ai/extension/).

## Why +1.4% instead of the paper's ~11%

These are candidate explanations, not tested attributions:

- **Universe:** 50 surviving, tech-heavy large caps vs Gatev's ~5,000-stock survivorship-bias-free CRSP universe (which includes delisted stocks). yfinance cannot provide delisted tickers, so every stock available today is a survivor.
- **Search space:** 1,225 candidate pairs vs ~12.5 million. The edge lives in the extreme tail of pair quality, and four orders of magnitude less selection power means my "top 20" pairs are far looser than his.
- **Sector mix:** 71% of Gatev's top-20 pairs were utilities, which are regulated, co-moving stocks with clean signals. My universe contains almost none.
- **Era:** my sample (2000–2026) sits in the post-1989 regime where the paper itself documents sharply lower returns (0.38%/month vs 1.18% pre-1989).

Directionally, the replication behaves as the paper predicts for this data: positive but small returns, concentrated in high-volatility periods.

An earlier version reported −4.6% annualised. The negative sign traced to two implementation bugs: global normalization distorting pair ranking across windows, and same-day signal lookahead. Both are documented and fixed in the DEVLOG.

## Known limitations

- Survivor-only universe. This can't be fixed with free data; revisit with CRSP/WRDS access or a historical index-constituents list.
- Overlapping-window statistics. Gatev's non-overlapping monthly aggregation (average across the ~6 live portfolios each month) is not yet implemented. The cumulative curve also compounds overlapping windows, so it is illustrative only.
- No transaction costs. The paper estimates ~162 bp per round trip, which at this return level would consume most of the edge.
- The committed vs employed capital distinction is not implemented: returns are per selected pair, whether or not it traded.

## Folder contents

```
replication/
├── README.md
├── DEVLOG.md              # session log + retrospective; bug history incl. superseded results
├── src/
│   ├── data.py            # universe + yfinance download
│   ├── pairs.py           # one window: formation, ranking, trading
│   └── run_replication.py # rolling loop, stats, exports
└── results/
    ├── window_returns_base.csv
    ├── summary_base.csv
    └── pairs_base.png
```

Paper notes are in [`../notes.md`](https://claude.ai/notes.md).

## How to run

```bash
pip install pandas numpy yfinance matplotlib python-dateutil
cd src
python run_replication.py
```

Data downloads from Yahoo Finance at runtime, so the numbers drift slightly as the sample extends.