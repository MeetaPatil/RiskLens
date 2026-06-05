import yfinance as yf
import numpy as np

data = yf.download("AAPL", period="1y")

data["Daily Return"] = data["Close"].pct_change()

returns = data["Daily Return"].dropna()

var_95 = np.percentile(returns, 5)

worst_returns = returns[returns <= var_95]

es_95 = worst_returns.mean()

print(f"95% VaR: {var_95*100:.2f}%")
print(f"95% Expected Shortfall: {es_95*100:.2f}%")