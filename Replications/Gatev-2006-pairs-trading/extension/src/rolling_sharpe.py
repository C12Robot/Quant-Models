"""Rolling Sharpe over time (Eden's statistical layer): has the edge decayed?

Descriptive only. Reads the replication's monthly series (no backtest rerun)
and computes a 36-month rolling Sharpe at each cost level.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

COST_LEVELS_BP = [0, 50]
WINDOW = 36         

HERE = Path(__file__).resolve().parent
REPL_RESULTS = HERE.parent.parent / "replication" / "results"
RESULTS_DIR = HERE.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def rolling_sharpe(r: pd.Series) -> pd.Series:
    return r.rolling(WINDOW).mean() / r.rolling(WINDOW).std() * np.sqrt(12)


def main() -> None:
    curves = {}
    for cost in COST_LEVELS_BP:
        r = pd.read_csv(REPL_RESULTS / f"monthly_returns_{cost}bp.csv",
                        index_col=0, parse_dates=True)["monthly_return"]
        curves[f"{cost} bp"] = rolling_sharpe(r)

    out = pd.DataFrame(curves).dropna()
    out.to_csv(RESULTS_DIR / "rolling_sharpe_36m.csv")

    print(f"36-month rolling Sharpe, {out.index[0]:%Y-%m} to {out.index[-1]:%Y-%m}")
    summary = pd.DataFrame({
        "min": out.min(), "max": out.max(), "last": out.iloc[-1],
        "share_positive": (out > 0).mean(),
    })
    print(summary.to_string(float_format=lambda x: f"{x:.2f}"))

    fig, ax = plt.subplots(figsize=(14, 6))
    out.plot(ax=ax)
    ax.axhline(0, color="red", linestyle="--")
    ax.set_title(f"{WINDOW}-Month Rolling Sharpe (annualised)")
    ax.set_ylabel("Sharpe")
    fig.tight_layout()
    fig.savefig(RESULTS_DIR / "rolling_sharpe_36m.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()