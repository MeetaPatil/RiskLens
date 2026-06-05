import yfinance as yf

data = yf.download("AAPL", period="1y")

data["Daily Return"] = data["Close"].pct_change()

volatility = data["Daily Return"].std()

print(f"Daily Volatility: {volatility:.4f}")
print(f"Daily Volatility (%): {volatility*100:.2f}%")