"""C1 test from ../HYPOTHESIS.md: mechanical scaling vs overreaction.

Reruns the replication backtest (gross, 0 bp) with trade logging, then compares,
by regime of the month a trade was entered:
  - trades per pair-month          (C1 and H1 both predict higher in high-vol)
  - vol-scaled return per trade    (H1: higher in high-vol; C1: equal)
  - convergence rate               (H1: higher in high-vol; C1: equal)

Trade metrics are averaged per entry month, then tested on that monthly series
with Newey-West standard errors, as in run_h1.py.
"""
import sys
from datetime import date
from pathlib import Path

import pandas as pd
import statsmodels.api as sm
from dateutil.relativedelta import relativedelta

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "replication" / "src"))

from data import load_prices                       # noqa: E402  (replication core)
from pairs import run_window                       # noqa: E402
from regimes import DEFINITIONS, load_vix, monthly_regimes   # noqa: E402

TOP_N_PAIRS = 20
MIN_OVERLAP_DAYS = 100
NW_LAGS = 6
START = date(2000, 1, 1)
END = date(2026, 7, 1)

RESULTS_DIR = HERE.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def collect_trades(prices: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """All round trips, plus the number of live pairs in each calendar month."""
    last_date = prices.index[-1].date()
    trades, live_pairs = [], {}
    current = START
    while current + relativedelta(months=18) <= last_date:
        daily = run_window(prices, current, TOP_N_PAIRS, MIN_OVERLAP_DAYS,
                           cost_bp=0.0, trades=trades)
        if daily is not None and not daily.empty:
            for m in daily.resample("ME").size().index:
                live_pairs[m] = live_pairs.get(m, 0) + TOP_N_PAIRS
        current += relativedelta(months=1)

    df = pd.DataFrame(trades)
    df["vol_scaled_return"] = df["gross_return"] / df["formation_sd"]
    df["entry_month"] = df["entry"].dt.to_period("M").dt.to_timestamp("M")
    return df, pd.Series(live_pairs).sort_index()


def monthly_metrics(trades: pd.DataFrame, live_pairs: pd.Series) -> pd.DataFrame:
    g = trades.groupby("entry_month")
    out = pd.DataFrame({
        "n_trades": g.size(),
        "vol_scaled_return": g["vol_scaled_return"].mean(),
        "convergence_rate": g["converged"].mean(),
    }).reindex(live_pairs.index)
    out["n_trades"] = out["n_trades"].fillna(0)
    out["trades_per_pair_month"] = out["n_trades"] / live_pairs
    return out


def hac(y: pd.Series, X: pd.DataFrame):
    return sm.OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": NW_LAGS})


def main() -> None:
    prices = load_prices(START, END)
    trades, live_pairs = collect_trades(prices)
    trades.to_csv(RESULTS_DIR / "c1_trades.csv", index=False)
    metrics = monthly_metrics(trades, live_pairs)

    regimes = monthly_regimes(load_vix(START, END))
    rows = []
    for definition in DEFINITIONS:
        for metric in ["trades_per_pair_month", "vol_scaled_return", "convergence_rate"]:
            df = pd.concat([metrics[metric], regimes[definition]], axis=1, join="inner").dropna()
            y, hi = df[metric], df[definition].astype(float)
            means = hac(y, pd.DataFrame({"high": hi, "low": 1 - hi}))
            diff = hac(y, sm.add_constant(hi.rename("high_minus_low")))
            rows.append({
                "definition": definition, "metric": metric,
                "mean_high": means.params["high"], "mean_low": means.params["low"],
                "diff": diff.params["high_minus_low"], "t_diff": diff.tvalues["high_minus_low"],
            })

    out = pd.DataFrame(rows)
    out.to_csv(RESULTS_DIR / "c1_test.csv", index=False)
    print(f"Round trips logged: {len(trades)} | converged: {trades['converged'].mean():.1%}")
    print(out.to_string(index=False, float_format=lambda x: f"{x:.4f}"))


if __name__ == "__main__":
    main()