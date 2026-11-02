# DEVLOG — jegadeesh-titman-1993-momentum

> Entries for 2026-09-27, 2026-10-09 and 2026-10-27 were reconstructed on 2026-11-02 from the working sessions, a few days after the fact. The 2026-11-02 entry was written the same day.

---

## 2026-09-27 — Paper reading and notes

- Read the wrong document first: Jegadeesh & Titman (2011), "Momentum", a literature review, not the 1993 paper. Caught it from the abstract and reference list (the review cites the 1993 paper as an external source). Kept as background context, not as the replication target.
- Read the actual 1993 paper (Journal of Finance, 48(1), 65–91). Notes compiled in `notes.md`; the 2011 material sits in a separate appendix so the two papers' claims are not mixed.
- Replication target: 6-month formation / 6-month holding (the paper's representative strategy). Verified against Table I on 2026-11-02: the 6/6 no-skip cell is 0.95%/month (t = 3.07).

## 2026-10-09 — Data setup

### What was built

- Universe loaded from `data/constituents.csv` (current S&P 500 constituents): 503 tickers. Symbols converted from `BRK.B` style to `BRK-B` for yfinance.
- Prices: yfinance, adjusted close, 1999-01 to 2025-12, cached to `data/prices.csv` so the download happens once.
- Monthly prices via `resample("ME").last()`; monthly returns via `pct_change(fill_method=None)`.
- Result: 324 months x 503 tickers; 390 tickers have 20+ years of history. Three tickers returned no data (HONA, FDXF, VYLR).

### Decisions

- **Universe is today's S&P 500 constituents (survivor-biased).** Hand-typing 500 tickers rejected (typos silently drop stocks). Free data cannot give delisted names. This bias matters more here than in Gatev: the loser decile is where bankruptcies and delistings would sit, so a survivor-only universe inflates loser returns and shrinks winners-minus-losers. Goes in the README as a limitation.
- **Sample 1999-2025 instead of the paper's 1965-1989.** Documented divergence.
- **No `dropna()` on the whole panel.** With 500 stocks it would wipe out most of the data. Stocks are ranked each month only if they have a valid J-month history on that date.

### Bugs hit

1. `FileNotFoundError`: `read_csv('constituents.csv')` resolves against the terminal's working directory, not the script folder. Fix: anchor with `Path(__file__).resolve().parent.parent / "data"`.
2. `NameError`: a variable (`path`, then `DATA_DIR`) used on a line above the line that defines it. Python reads top to bottom.
3. `Path` (the class) passed where `path` (the variable) was meant.
4. Downloaded into `data` but referenced `prices` later.
5. Overwrote the DataFrame with `df.head().columns` (assigned column names to the ticker variable).

## 2026-10-27 — J=6/K=6 backtest

### What was built

- **Ranking:** J-month past return via `monthly_prices.pct_change(periods=J)`; cross-section at the formation date; deciles via `pd.qcut(signal, 10, labels=False)` (0 = losers, 9 = winners). At 2005-12 there were 384 stocks with a valid history, 38-39 per decile.
- **Holding:** K months starting the month after formation (`iloc[i+1 : i+1+K]`), equal-weighted, winners minus losers.
- **Single-date check (2005-12, J=6, K=6):** monthly winner-minus-loser of +6.3%, -2.8%, +4.3%, +2.1%, -2.7%, +5.3%, mean about +2.1%/month. One date is noise; this only confirmed the mechanics.
- **`wml(form_date, J, K)`:** one sub-portfolio as a function; returns `None` when the date has less than J months of history or fewer than K months remain.
- **Overlapping portfolios:** loop over every formation date, collect results in a dict, build a DataFrame (rows = holding months, columns = formation dates), average across columns. In the middle of the sample exactly 6 sub-portfolios are live per month.

### Decisions

- **Only months with all K sub-portfolios live are used** (307 of 317 holding months). The 10 ramp-up and ramp-down months have 1-5 live sub-portfolios and are dropped.
- **Guard dates:** skip formation dates with `i < J` or `i + K >= len(monthly_returns)`; 312 formation dates remain.

### Bugs hit

1. `wml` first version only subtracted two global variables from the 2005-12 test. It ignored its arguments, so any date would return the 2005 answer. Fix: move every calculation that depends on `form_date`, `J` or `K` inside the function.
2. Indentation: only the first line of the function body was indented, so the rest ran as global code and `return` sat outside the function.

### Results (J=6, K=6, contiguous, 307 months)

||Monthly mean|t-stat|Months|
|---|---|---|---|
|Full sample|-0.023%|-0.06|307|
|Through 2009|-0.43%|-0.50|120|
|2010 onward|+0.24%|+0.79|187|

### Diagnostics

- **Worst months:** 2009-04 (-43.5%), 2002-11 (-36.3%), 2001-01 (-30.8%), 2023-01 (-16.0%), 2008-01 (-15.4%). These match known momentum-crash episodes (rebounds after market declines). Three of the five are Januaries, consistent with the paper's January loss.
- **Seasonality by calendar month:** January is negative (-1.6%, vs about -7% in the paper). April is -3.3%, dominated by the single 2009-04 observation; the paper has April as its strongest month. Each calendar-month mean has a standard error of about 1.3 percentage points, so most of the 12 averages are noise.
- Decided against tuning parameters until the number looks good; that would be data-snooping.

## 2026-11-02 — Full grid, skip variant, leg diagnostic, write-up

### What was built

- `run_strategy` / `strategy(J, K, skip)`: the date loop, overlap and full-month mask wrapped in a function, then a nested loop over J, K in {3, 6, 9, 12} for the full 16-cell grid.
- **Skip variant:** one month between ranking and holding. Ranking signal read at row `i - skip` (prices through month t-1), holding still starts at `i + 1` for K months. Guard becomes `i - skip < J`.
- `legs(J, K, skip)`: returns winners and losers separately so each leg can be compared with the market and with the paper.
- Results exported to `results/` (two mean grids, two t-stat grids, leg means).

### Decisions

- **Skip of one month** as the monthly-data analogue of the paper's one-week skip. Motivated by the paper's own design, not by the contiguous results.
- **All 16 cells reported for both variants**, including the bad ones. No cell selection.
- **Leg diagnostic added as a test of the survivorship hypothesis**, with the prediction stated first (loser leg too high).
- **Stopped adding experiments after that.** Further variants (quintiles, universe tweaks) would be tuning toward a positive result.

### Bugs hit

1. Nested loop first written with C++-style braces and the J/K loops placed inside the date loop (`results` overwritten for every pair, `if out is not None` outside the loop that set `out`). Python blocks use a colon and indentation; the date loop belongs inside the strategy function.
2. `import matplotlib as plt` instead of `import matplotlib.pyplot as plt`.
3. First skip attempt: signal still read at row `i` (no skip), and the holding slice used `K + skip` months, which makes each sub-portfolio longer instead of skipping a month and breaks the all-K-live mask.
4. `skip = 1` hardcoded inside `wml`, overriding the argument.
5. `skip` not passed from the strategy function to `wml`, nor from the grid loop to the strategy function; the "skip=1" grid came out identical to skip=0 until fixed.
6. `wml` changed to return a tuple of three Series, which broke the strategy function that expected a single Series. Fixed by keeping `wml` returning `(winners, losers, diff)` and indexing `out[2]` in the grid wrapper and `out[0]`/`out[1]` in `legs`.

### Results

Winners minus losers, average monthly return; full grids in `results/` and the README.

- **Contiguous:** 14 of 16 cells negative; none significant (best cell +0.02%, t = 0.04; worst J=12/K=9 at -0.38%, t = -1.02). The (6, 6) cell is -0.023%, t = -0.06.
- **One-month skip:** 5 of 16 cells slightly positive, all at short horizons (J=3/K=3 +0.07%, t = 0.20); none significant.
- Paper (Table I): all 16 positive, nearly all significant; best J=12/K=3 at 1.31% (no skip) and 1.49% (one-week skip); 6/6 no-skip 0.95% (t = 3.07), now verified directly against the PDF.

**Leg diagnostic (J=6, K=6, contiguous):** winners 1.89%/month, losers 1.92%, equal-weighted market 1.41%. The paper's Table I has winners 1.74% and losers 0.79%. The winner leg matches; the loser leg is about 1.1 points too high, which accounts for the whole gap. Consistent with survivorship bias in the universe. Not a controlled test: high-volatility extreme deciles and the 2002/2009/2020 rebounds could also contribute.

### Open items

- [x] Skip-month variant (2026-11-02)
- [x] Full 4x4 J x K grid, both variants (2026-11-02)
- [x] Verify the 6/6 no-skip cell in Table I directly (0.95%, t = 3.07) (2026-11-02)
- [x] Results exported to `results/` (2026-11-02)
- [x] README written (2026-11-02)
- [ ] Commit and push; root README row added
- WONTFIX: exact non-January mean for the 6/6 strategy. Seasonality is not a core replication target here, and the per-month averages are mostly noise.
- WONTFIX: paper's Section III decomposition, size/beta subsamples, event-time and earnings-announcement analyses. Out of scope for this replication; listed as not replicated in the README.

## Known limitations (carried to README)

- Survivor-only universe, biased against momentum via the loser decile. Revisit condition: CRSP/WRDS access or a historical constituents list.
- Sample 2000-2025 vs the paper's 1965-1989; monthly data only, so the paper's one-week skip is approximated by one month.
- About 38 stocks per decile vs hundreds in the paper.
- No transaction costs.

## Learned

- Python scope and order: a variable must be defined above the line that uses it; indentation defines blocks; a function must use its arguments, not globals.
- `pct_change(periods=n)` on monthly data for n-month returns; `qcut` for deciles; `iloc` for positional slicing; building a DataFrame from a dict of Series aligns on the index; `.unstack()` turns pair-keyed values into a table.