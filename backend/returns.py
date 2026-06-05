import yfinance as yf

# Download Apple stock data
data = yf.download("AAPL", period="3mo")

# Calculate daily returns
data["Daily Return"] = data["Close"].pct_change()

# Show last 10 rows
print(data[["Close", "Daily Return"]].tail(10))