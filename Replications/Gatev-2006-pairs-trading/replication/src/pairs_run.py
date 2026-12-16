"""Rolling Gatev (2006) replication (pairs_run.py): base variant only. Writes to ../results.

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
START = date(2000, 1, 1)
END = date(2026, 7, 1)

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def main() -> None:
    prices = load_prices(START, END)
    last_date = prices.index[-1].date()

    # ---- rolling loop: one monthly-return column per portfolio ----
    portfolio_monthly = {}
    current = START
    while current + relativedelta(months=18) <= last_date:   # full 12m+6m must fit
        daily = run_window(prices, current, TOP_N_PAIRS, MIN_OVERLAP_DAYS)
        if daily is not None and not daily.empty:
            # compound daily returns within each calendar month
            monthly = (1 + daily).resample("ME").prod() - 1
            portfolio_monthly[str(current + relativedelta(months=12))] = monthly
        current += relativedelta(months=1)

    # rows = calendar months, columns = portfolios (NaN where a portfolio isn't live)
    grid = pd.DataFrame(portfolio_monthly)
    live_count = grid.notna().sum(axis=1)
    monthly_ret = grid.mean(axis=1)            # average across live portfolios

    # ---- stats on the non-overlapping monthly series ----
    n = len(monthly_ret)
    mean_m = monthly_ret.mean()
    std_m = monthly_ret.std()
    annualised = (1 + mean_m) ** 12 - 1
    sharpe = mean_m / std_m * np.sqrt(12)
    t_stat = mean_m / (std_m / np.sqrt(n))     # plain t-stat; Newey-West comes in extension
    cumulative = (1 + monthly_ret).cumprod()

    print(f"Portfolios run: {grid.shape[1]} | months: {n}")
    print(f"Mean monthly return: {mean_m:.4%}  (t = {t_stat:.2f})")
    print(f"Annualised return:   {annualised:.4%}")
    print(f"Sharpe (monthly, annualised): {sharpe:.4f}")
    print(f"Final cumulative:    {cumulative.iloc[-1]:.4f}")

    # ---- exports ----
    pd.DataFrame({"monthly_return": monthly_ret, "live_portfolios": live_count}) \
        .to_csv(RESULTS_DIR / "monthly_returns_base.csv")
    pd.DataFrame(
        {"mean_monthly": [mean_m], "t_stat": [t_stat], "annualised_return": [annualised],
         "sharpe": [sharpe], "months": [n], "portfolios": [grid.shape[1]]}
    ).to_csv(RESULTS_DIR / "summary_base.csv", index=False)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 8))
    monthly_ret.plot(ax=ax1)
    ax1.axhline(0, color="red", linestyle="--")
    ax1.set_title("Monthly Returns (average of live portfolios, base)")
    cumulative.plot(ax=ax2, color="green")
    ax2.axhline(1, color="red", linestyle="--")
    ax2.set_title("Cumulative Return")
    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "pairs_base.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()