import yfinance as yf

tickers = ["AAPL", "MSFT", "TSLA", "GLD"]

data = yf.download(tickers, period="1y")["Close"]

returns = data.pct_change().dropna()

correlation_matrix = returns.corr()

print(correlation_matrix)