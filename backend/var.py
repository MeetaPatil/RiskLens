import yfinance as yf
import numpy as np

# Download Apple data
data = yf.download("AAPL", period="1y")

# Calculate daily returns
data["Daily Return"] = data["Close"].pct_change()

# Remove missing values
returns = data["Daily Return"].dropna()

# 95% Historical VaR
var_95 = np.percentile(returns, 5)

print(f"95% Daily VaR: {var_95:.4f}")
print(f"95% Daily VaR (%): {var_95*100:.2f}%")