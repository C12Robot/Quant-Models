"""Rolling Gatev (2006) replication: base variant at several cost levels. Writes to ../results.

Monthly aggregation (as in the paper): a new 6-month portfolio starts every
month, so up to 6 run at once. Each calendar month's return is the average of
the returns of every portfolio live in that month, giving one non-overlapping
monthly series. All statistics are computed on that series.
"""
from datetime import date
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from dateutil.relativedelta import relativedelta

from data import load_prices
from pairs import run_window

TOP_N_PAIRS = 20
MIN_OVERLAP_DAYS = 100
COST_LEVELS_BP = [0, 50, 162]      # per round trip; 162 = paper's estimate
START = date(2000, 1, 1)
END = date(2026, 7, 1)

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def monthly_series(prices: pd.DataFrame, cost_bp: float) -> pd.DataFrame:
    """Non-overlapping monthly returns: average of all portfolios live each month."""
    last_date = prices.index[-1].date()
    portfolio_monthly = {}
    current = START
    while current + relativedelta(months=18) <= last_date:   
        daily = run_window(prices, current, TOP_N_PAIRS, MIN_OVERLAP_DAYS, cost_bp)
        if daily is not None and not daily.empty:
            monthly = (1 + daily).resample("ME").prod() - 1
            portfolio_monthly[str(current + relativedelta(months=12))] = monthly
        current += relativedelta(months=1)

    grid = pd.DataFrame(portfolio_monthly)
    return pd.DataFrame({
        "monthly_return": grid.mean(axis=1),
        "live_portfolios": grid.notna().sum(axis=1),
    })


def stats(r: pd.Series) -> dict:
    n, mean_m, std_m = len(r), r.mean(), r.std()
    return {
        "months": n,
        "mean_monthly": mean_m,
        "t_stat": mean_m / (std_m / np.sqrt(n)),  
        "annualised_return": (1 + mean_m) ** 12 - 1,
        "sharpe": mean_m / std_m * np.sqrt(12),
        "final_cumulative": (1 + r).prod(),
    }


def main() -> None:
    prices = load_prices(START, END)

    rows, curves = [], {}
    for cost in COST_LEVELS_BP:
        series = monthly_series(prices, cost)
        series.to_csv(RESULTS_DIR / f"monthly_returns_{cost}bp.csv")
        s = stats(series["monthly_return"])
        rows.append({"cost_bp": cost, **s})
        curves[f"{cost} bp"] = (1 + series["monthly_return"]).cumprod()

    summary = pd.DataFrame(rows)
    summary.to_csv(RESULTS_DIR / "summary_base.csv", index=False)
    print(summary.to_string(index=False, float_format=lambda x: f"{x:.4f}"))

    fig, ax = plt.subplots(figsize=(14, 6))
    for label, curve in curves.items():
        curve.plot(ax=ax, label=label)
    ax.axhline(1, color="red", linestyle="--")
    ax.set_title("Cumulative Return by Transaction Cost (per round trip)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "pairs_base.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()