import yfinance as yf
import pandas as pd
import numpy as np

# Portfolio
tickers = ["AAPL", "MSFT", "TSLA", "GLD"]
weights = np.array([0.4, 0.3, 0.2, 0.1])

# Download data
data = yf.download(tickers, period="1y")["Close"]

# Returns
returns = data.pct_change().dropna()

# Portfolio returns
portfolio_returns = returns.dot(weights)

# Historical VaR
var_95 = np.percentile(portfolio_returns, 5)

print(f"Portfolio 95% VaR: {var_95:.4f}")
print(f"Portfolio 95% VaR (%): {var_95*100:.2f}%")