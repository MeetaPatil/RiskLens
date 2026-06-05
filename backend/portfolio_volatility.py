import yfinance as yf
import numpy as np

# Portfolio
tickers = ["AAPL", "MSFT", "TSLA", "GLD"]
weights = np.array([0.4, 0.3, 0.2, 0.1])

# Download data
data = yf.download(tickers, period="1y")["Close"]

# Daily returns
returns = data.pct_change().dropna()

# Covariance matrix
cov_matrix = returns.cov()

# Portfolio variance
portfolio_variance = np.dot(
    weights.T,
    np.dot(cov_matrix, weights)
)

# Portfolio volatility
portfolio_volatility = np.sqrt(portfolio_variance)

print(f"Portfolio Daily Volatility: {portfolio_volatility:.4f}")
print(f"Portfolio Daily Volatility (%): {portfolio_volatility*100:.2f}%")