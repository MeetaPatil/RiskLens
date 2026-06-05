portfolio = {
    "AAPL": 0.40,
    "MSFT": 0.30,
    "TSLA": 0.20,
    "GLD": 0.10
}

print("Portfolio Allocation")

for asset, weight in portfolio.items():
    print(asset, ":", weight*100, "%")