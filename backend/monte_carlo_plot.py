import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt

# Download data
data = yf.download("AAPL", period="1y", auto_adjust=True)

close_prices = data["Close"]["AAPL"].dropna()

returns = close_prices.pct_change().dropna()

mean_return = returns.mean()
volatility = returns.std()

current_price = close_prices.iloc[-1]

num_simulations = 1000
simulated_prices = []

for _ in range(num_simulations):
    shock = np.random.normal()
    future_price = current_price * (
        1 + mean_return + volatility * shock
    )
    simulated_prices.append(future_price)

plt.hist(simulated_prices, bins=30)

plt.title("Monte Carlo Simulation - AAPL")
plt.xlabel("Future Price")
plt.ylabel("Frequency")

plt.show()