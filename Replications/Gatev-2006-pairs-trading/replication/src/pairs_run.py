"""Rolling Gatev (2006) replication: base variant only. Writes to ../results."""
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

    windows = []
    current = START
    while current + relativedelta(months=18) <= last_date:   
        avg = run_window(prices, current, TOP_N_PAIRS, MIN_OVERLAP_DAYS)
        if avg is not None:
            windows.append((str(current + relativedelta(months=12)), avg))
        current += relativedelta(months=1)

    results = pd.DataFrame(windows, columns=["trading_start", "avg_return"])
    results.set_index("trading_start", inplace=True)

    mean_6m = results["avg_return"].mean()
    annualised = (1 + mean_6m) ** 2 - 1
    sharpe = mean_6m / results["avg_return"].std() * np.sqrt(2)
    cumulative = (1 + results["avg_return"]).cumprod()

    print(f"Windows run: {len(results)}")
    print(f"Annualised Return: {annualised:.4%}")
    print(f"Sharpe (overlapping-window, inflated): {sharpe:.4f}")
    print(f"Final Cumulative: {cumulative.iloc[-1]:.4f}")

    results.to_csv(RESULTS_DIR / "window_returns_base.csv")
    pd.DataFrame(
        {"annualised_return": [annualised], "sharpe": [sharpe], "windows": [len(results)]}
    ).to_csv(RESULTS_DIR / "summary_base.csv", index=False)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 8))
    results["avg_return"].plot(ax=ax1)
    ax1.axhline(0, color="red", linestyle="--")
    ax1.set_title("Rolling 6-Month Window Returns (base)")
    cumulative.plot(ax=ax2, color="green")
    ax2.axhline(1, color="red", linestyle="--")
    ax2.set_title("Cumulative Return")
    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "pairs_base.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()