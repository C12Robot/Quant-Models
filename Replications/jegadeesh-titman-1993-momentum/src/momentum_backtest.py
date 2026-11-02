import pandas as pd
import numpy as np
import yfinance as yf
from pathlib import Path
import matplotlib.pyplot as plt 

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
prices_path = DATA_DIR / "prices.csv"

START = "1999-01-01"
END = "2026-01-01"

df = pd.read_csv(DATA_DIR / "constituents.csv")
tickers = df["Symbol"].str.replace(".", "-", regex=False).tolist()

if prices_path.exists():
    prices = pd.read_csv(prices_path, index_col=0, parse_dates=True)
else:
    prices = yf.download(tickers, start=START, end=END, auto_adjust=True)["Close"]
    prices.to_csv(prices_path)

monthly_prices = prices.resample("ME").last()
monthly_returns = monthly_prices.pct_change(fill_method=None)



def wml(form_date, J, K, skip=0):
    i = monthly_returns.index.get_loc(form_date)
    if i-skip < J or i + K >= len(monthly_returns):
        return None

    past_ret = monthly_prices.pct_change(periods=J, fill_method=None)
    signal = past_ret.iloc[i-skip].dropna()

    deciles = pd.qcut(signal, 10, labels=False)
    winners = deciles[deciles == 9].index
    losers = deciles[deciles == 0].index

    holding = monthly_returns.iloc[i+1 : i+1 + K]

    holding_win = holding[winners].mean(axis=1)
    holding_loss = holding[losers].mean(axis=1)
    diff = holding_win - holding_loss
    return holding_win, holding_loss, diff

def stats(s):
    m = s.mean()
    t = m/(s.std()/ np.sqrt(len(s)))
    return m,t,len(s)

def strategy(J,K,skip=0):
    results={}
    for d in monthly_returns.index:
        out = wml(d,J,K,skip)
        if out is not None:
            results[d]=out[2]
    
    sub = pd.DataFrame(results)
    full = sub.notna().sum(axis=1) == K
    return sub[full].mean(axis=1)

def legs(J,K,skip=0):
    wins,losses = {},{}
    for d in monthly_returns.index:
        out = wml(d,J,K,skip)
        if out is not None:
            wins[d] = out[0]
            losses[d] = out[1]
    w = pd.DataFrame(wins)
    l = pd.DataFrame(losses)
    full = w.notna().sum(axis=1) == K
    return w[full].mean(axis=1), l[full].mean(axis=1)

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)

for skip in [0,1]:
    grid={}
    for J in [3,6,9,12]:
        for K in [3,6,9,12]:
            m,t,n = stats(strategy(J,K,skip))
            grid[(J,K)] = (m,t)
    mean_table = pd.Series({k: v[0] for k,v in grid.items()}).unstack()
    t_table = pd.Series({k: v[1] for k,v in grid.items()}).unstack()
    mean_table.to_csv(RESULTS_DIR / f"grid_mean_skip{skip}.csv")
    t_table.to_csv(RESULTS_DIR / f"grid_to_skip{skip}.csv")

win, lose = legs(6,6,0)
market = monthly_returns.mean(axis=1).loc[win.index]
pd.DataFrame({"winners": [win.mean()], "losers": [lose.mean()], "market": [market.mean()]}).to_csv(RESULTS_DIR / "legs_6_6.csv", index=False)
