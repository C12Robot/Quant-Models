"""H1 test from ../HYPOTHESIS.md: mean monthly return in high-vol vs low-vol months.

Reads the replication's monthly series (no backtest is rerun here), joins the
regime labels, and estimates with Newey-West (HAC) standard errors.
Runs the primary regime definition plus the two pre-registered robustness ones.
"""
from datetime import date
from pathlib import Path

import pandas as pd
import statsmodels.api as sm

from regimes import DEFINITIONS, load_vix, monthly_regimes

COST_LEVELS_BP = [0, 50, 162]
NW_LAGS = 6       

HERE = Path(__file__).resolve().parent
REPL_RESULTS = HERE.parent.parent / "replication" / "results"
RESULTS_DIR = HERE.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def hac(y: pd.Series, X: pd.DataFrame):
    return sm.OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": NW_LAGS})


def main() -> None:
    regimes = monthly_regimes(load_vix(date(2000, 1, 1), date(2026, 7, 1)))

    rows = []
    for definition in DEFINITIONS:
        for cost in COST_LEVELS_BP:
            ret = pd.read_csv(REPL_RESULTS / f"monthly_returns_{cost}bp.csv",
                              index_col=0, parse_dates=True)["monthly_return"]
            df = pd.concat([ret, regimes[definition]], axis=1, join="inner").dropna()
            y = df["monthly_return"]
            hi = df[definition].astype(float)

            # mean in each regime: y on two dummies, no constant
            means = hac(y, pd.DataFrame({"high": hi, "low": 1 - hi}))
            # difference: y on constant + high dummy; slope = high minus low
            diff = hac(y, sm.add_constant(hi.rename("high_minus_low")))

            rows.append({
                "definition": definition, "cost_bp": cost,
                "n_high": int(hi.sum()), "n_low": int((1 - hi).sum()),
                "mean_high": means.params["high"], "t_high": means.tvalues["high"],
                "mean_low": means.params["low"], "t_low": means.tvalues["low"],
                "diff": diff.params["high_minus_low"], "t_diff": diff.tvalues["high_minus_low"],
            })

    out = pd.DataFrame(rows)
    out.to_csv(RESULTS_DIR / "h1_regime_test.csv", index=False)
    print(out.to_string(index=False, float_format=lambda x: f"{x:.4f}"))


if __name__ == "__main__":
    main()