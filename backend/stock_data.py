import yfinance as yf

ticker = "AAPL"

data = yf.download(ticker, period="1mo")

print(data.head())

