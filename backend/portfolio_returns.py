import yfinance as yf
import pandas as pd

# Portfolio assets
tickers = ["AAPL", "MSFT", "TSLA", "GLD"]

# Download data
data = yf.download(tickers, period="1y")["Close"]

print(data.head())

returns = data.pct_change()

print(returns.head())