"""Universe and price download for the Gatev (2006) replication."""
from datetime import date

import pandas as pd
import yfinance as yf

TICKERS = [
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'BRK-B',
    'JPM', 'JNJ', 'V', 'PG', 'UNH', 'HD', 'MA', 'DIS', 'BAC', 'XOM',
    'PFE', 'KO', 'PEP', 'ABBV', 'AVGO', 'COST', 'TMO', 'MRK', 'ACN',
    'WMT', 'CVX', 'ABT', 'MCD', 'NEE', 'LIN', 'DHR', 'TXN', 'PM',
    'CRM', 'QCOM', 'AMD', 'HON', 'LOW', 'UPS', 'CAT', 'GS', 'MS',
    'BLK', 'SPGI', 'AXP', 'RTX', 'DE'
]


def load_prices(start: date, end: date, tickers: list[str] = TICKERS) -> pd.DataFrame:
    """Daily auto-adjusted closes, one column per ticker."""
    data = yf.download(tickers, start=str(start), end=str(end), auto_adjust=True)
    return data["Close"][tickers]