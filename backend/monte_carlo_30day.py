import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt

# Download Apple stock data
data = yf.download("AAPL", period="1y", auto_adjust=True)

# Extract close prices
close_prices = data["Close"]["AAPL"].dropna()

# Calculate returns
returns = close_prices.pct_change().dropna()

# Statistics
mean_return = returns.mean()
volatility = returns.std()

# Current stock price
current_price = close_prices.iloc[-1]

# Simulation settings
num_simulations = 100
num_days = 30

# Create chart
plt.figure(figsize=(10, 6))

# Run simulations
for i in range(num_simulations):

    prices = [current_price]

    for day in range(num_days):

        shock = np.random.normal()

        next_price = prices[-1] * (
            1 + mean_return + volatility * shock
        )

        prices.append(next_price)

    plt.plot(prices)

plt.title("30-Day Monte Carlo Simulation - AAPL")
plt.xlabel("Days")
plt.ylabel("Stock Price")

plt.show()