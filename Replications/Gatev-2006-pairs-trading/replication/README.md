# Gatev, Goetzmann & Rouwenhorst (2006): Replication

Independent replication of the distance-method pairs trading strategy, following the paper's methodology only. Results are compared against the paper's published findings, with the divergence discussed.

**Paper:** Gatev, Goetzmann & Rouwenhorst (2006). _Pairs Trading: Performance of a Relative Value Arbitrage Rule._ Review of Financial Studies. [SSRN 141615](https://ssrn.com/abstract=141615)

**Scope:** This folder contains the paper's method and nothing else. Anything not in the paper (the VIX regime filter, cointegration tests, decay analysis) lives in [`../extension/`](https://claude.ai/extension/).

**Status:** Core methodology, monthly aggregation and transaction costs implemented. Employed-capital returns not yet implemented (see Known limitations).

---

## The paper's claim

Rank all stock pairs by the sum of squared deviations between normalized price paths over a 12-month formation window. Trade the closest pairs for 6 months, entering when the spread exceeds 2 formation-period standard deviations (long the loser, short the winner) and exiting when prices cross. On CRSP data 1962–2002, the top 20 pairs earned ~11% annualised excess return: market-neutral, robust to transaction costs, and not explained by simple mean reversion.

## What I built

A Python/pandas implementation of the methodology:

- **Universe:** 50 hardcoded liquid US large caps (see Known limitations for why)
- **Data:** yfinance daily closes, 2000–2026, auto-adjusted
- **Formation:** 12 months. Prices are normalized to the formation window's first row, and formation and trading periods share that base so the SD thresholds stay on one scale. Pairs are ranked by minimum sum of squared spread deviations via exhaustive `itertools.combinations`; the top 20 are selected; pairs with <100 overlapping days are excluded.
- **Trading:** 6 months. Enter at ±2 formation-period SD, exit at the spread's zero-crossing; positions still open at the end are closed. Positions are lagged one day to remove same-day lookahead.
- **Monthly aggregation (as in the paper):** a new portfolio starts every month, so up to 6 run at once. Each calendar month's return is the average across all live portfolios, giving one non-overlapping monthly series (306 months). All statistics use this series.
- **Returns:** committed capital, averaged over all 20 selected pairs whether or not they traded.
- **Transaction costs:** each position change is charged half a round trip; results are reported at 0, 50 and 162 bp per round trip (162 bp is the paper's estimate).

## Results

|Cost per round trip|Annualised return|Mean monthly|t-stat|Sharpe|Growth of $1|
|---|---|---|---|---|---|
|0 bp|+1.48%|+0.12%|1.82|0.36|1.42|
|50 bp|+0.26%|+0.02%|0.32|0.06|1.05|
|162 bp|−2.43%|−0.21%|−3.05|−0.60|0.52|

Before costs the strategy earns a small positive return that is not significant at the 5% level. At 50 bp the edge is effectively zero, and at the paper's 162 bp estimate the strategy loses money with statistical significance. 162 bp reflects 1962–2002 trading costs; costs for modern large caps are plausibly far lower, but the edge is already gone at 50 bp, so the conclusion holds across any realistic cost level.

Gross returns are concentrated around 2008–09, consistent with the paper's finding that pairs profits cluster in volatile periods. Whether that concentration reflects overreaction or a mechanical effect is tested in [`../extension/`](https://claude.ai/extension/).

An earlier version computed statistics on overlapping 6-month windows. That inflated the cumulative curve (6.6x vs 1.42x) and made the significance tests unreliable; the mean return was essentially unchanged.

## Why +1.5% instead of the paper's ~11%

These are candidate explanations, not tested attributions:

- **Universe:** 50 surviving, tech-heavy large caps vs Gatev's ~5,000-stock survivorship-bias-free CRSP universe (which includes delisted stocks). yfinance cannot provide delisted tickers, so every stock available today is a survivor.
- **Search space:** 1,225 candidate pairs vs ~12.5 million. The edge lives in the extreme tail of pair quality, and four orders of magnitude less selection power means my "top 20" pairs are far looser than his.
- **Sector mix:** 71% of Gatev's top-20 pairs were utilities, which are regulated, co-moving stocks with clean signals. My universe contains almost none.
- **Era:** my sample (2000–2026) sits in the post-1989 regime where the paper itself documents sharply lower returns (0.38%/month vs 1.18% pre-1989).

An earlier version reported −4.6% annualised. The negative sign traced to two implementation bugs: global normalization distorting pair ranking across windows, and same-day signal lookahead. Both are documented and fixed in the DEVLOG.

## Known limitations

- Survivor-only universe. This can't be fixed with free data; revisit with CRSP/WRDS access or a historical index-constituents list.
- Employed-capital returns (averaging only pairs that traded) are not implemented; only committed-capital returns are reported.
- Pair returns are averaged daily, which is equivalent to daily rebalancing to equal weights; the paper compounds each pair's return over the period. The difference is expected to be small.
- The cost model is a flat charge per position change. It ignores short-borrow fees and market impact, and 162 bp is a historical estimate rather than a modern one.
- Significance uses plain t-statistics; Newey-West standard errors are used in the extension.

## Folder contents

```
replication/
├── README.md
├── DEVLOG.md              # session log + retrospective; bug history incl. superseded results
├── src/
│   ├── data.py            # universe + yfinance download
│   ├── pairs.py           # one window: formation, ranking, trading, costs
│   └── pairs_run.py       # rolling loop, monthly aggregation, stats at each cost level
└── results/
    ├── monthly_returns_0bp.csv
    ├── monthly_returns_50bp.csv
    ├── monthly_returns_162bp.csv
    ├── summary_base.csv
    └── pairs_base.png
```

Paper notes are in [`../notes.md`](https://claude.ai/notes.md).

## How to run

```bash
pip install pandas numpy yfinance matplotlib python-dateutil
cd src
python pairs_run.py
```

Data downloads from Yahoo Finance at runtime, so the numbers drift slightly as the sample extends.