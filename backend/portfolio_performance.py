import yfinance as yf
import pandas as pd

# Portfolio weights
weights = [0.4, 0.3, 0.2, 0.1]

# Assets
tickers = ["AAPL", "MSFT", "TSLA", "GLD"]

# Download prices
data = yf.download(tickers, period="1y")["Close"]

# Calculate returns
returns = data.pct_change().dropna()

# Portfolio return
returns["Portfolio"] = returns.dot(weights)

print("\nPortfolio Daily Returns (%)\n")

print((returns[["Portfolio"]] * 100).head().round(2))