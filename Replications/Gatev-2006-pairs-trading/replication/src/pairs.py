"""Formation and trading logic for one Gatev (2006) window."""
from datetime import date
from itertools import combinations

import pandas as pd
from dateutil.relativedelta import relativedelta


def run_window(prices: pd.DataFrame, formation_start: date,
               top_n: int = 20, min_overlap: int = 100,
               cost_bp: float = 0.0) -> pd.Series | None:
    """Form pairs on 12m, trade 6m. Returns daily average return across pairs
    (net of cost_bp per round trip), or None if skipped."""
    formation_end = formation_start + relativedelta(months=12)
    trading_start = formation_end
    trading_end = formation_end + relativedelta(months=6)
    tickers = list(prices.columns)

    # Fix 1: normalize within the window. One base (the formation window's first
    # row) shared by formation and trading prices, so the formation-period SD and
    # the trading-period spread live on the same scale. Tickers not yet trading at
    # the base date become NaN and drop out via the overlap check.
    window_prices = prices.loc[str(formation_start):str(trading_end)]
    if window_prices.empty:
        return None
    normalized = window_prices / window_prices.iloc[0]

    formation_data = normalized.loc[str(formation_start):str(formation_end)]
    trading_data = normalized.loc[str(trading_start):str(trading_end)]

    pairs = []
    for a, b in combinations(tickers, 2):
        pair_data = formation_data[[a, b]].dropna()
        if len(pair_data) < min_overlap:
            continue
        spread = pair_data[a] - pair_data[b]
        pairs.append((a, b, (spread ** 2).sum(), spread.std()))

    if not pairs:
        return None
    pairs_df = (
        pd.DataFrame(pairs, columns=["a", "b", "distance", "std"])
        .sort_values("distance")
        .head(top_n)
    )

    pair_daily = []
    for _, row in pairs_df.iterrows():
        a, b, std = row["a"], row["b"], row["std"]
        spread = trading_data[a] - trading_data[b]

        positions = []
        position = 0
        for value in spread:
            if position == 0:
                if value > 2 * std:
                    position = -1      
                elif value < -2 * std:
                    position = 1       
            elif position == 1 and value >= 0:
                position = 0
            elif position == -1 and value <= 0:
                position = 0
            positions.append(position)

        positions = pd.Series(positions, index=spread.index)
        positions = positions.shift(1).fillna(0)

        daily_ret = trading_data[[a, b]].pct_change()
        pair_ret = (positions * (daily_ret[a] - daily_ret[b])).fillna(0)

        changes = positions.diff().abs().fillna(positions.abs())
        if positions.iloc[-1] != 0:            
            changes.iloc[-1] += 1
        pair_ret -= changes * (cost_bp / 10_000) / 2
        pair_daily.append(pair_ret)

    return pd.concat(pair_daily, axis=1).mean(axis=1)