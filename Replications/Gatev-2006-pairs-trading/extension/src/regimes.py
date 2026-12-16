"""Volatility regime labels, as pre-registered in ../HYPOTHESIS.md.

Primary: a month is high-vol if VIX at the PRIOR month-end is above its
trailing 252-trading-day median (median also measured at that prior month-end).

Robustness (pre-registered, reported regardless of outcome):
- vix20:   VIX at prior month-end > 20
- tercile: VIX at prior month-end in the top third of its trailing 252-day range
           (above the trailing 2/3 quantile)

Only information available before the month starts is used: no lookahead.
"""
from datetime import date

import pandas as pd
import yfinance as yf

TRAILING_DAYS = 252
DEFINITIONS = ["median", "vix20", "tercile"]


def load_vix(start: date, end: date) -> pd.Series:
    vix = yf.download("^VIX", start=str(start), end=str(end), auto_adjust=True)["Close"]
    return vix.squeeze().rename("vix")


def monthly_regimes(vix: pd.Series) -> pd.DataFrame:
    """One row per month (month-end index). Labels apply to the month in that row."""
    daily = pd.DataFrame({
        "vix": vix,
        "trailing_median": vix.rolling(TRAILING_DAYS).median(),
        "trailing_q67": vix.rolling(TRAILING_DAYS).quantile(2 / 3),
    })

    month_end = daily.resample("ME").last()

    prior = month_end.shift(1).dropna()

    out = pd.DataFrame({"vix_prior": prior["vix"]})
    out["median"] = prior["vix"] > prior["trailing_median"]  
    out["vix20"] = prior["vix"] > 20
    out["tercile"] = prior["vix"] > prior["trailing_q67"]
    return out