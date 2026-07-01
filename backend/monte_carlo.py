import yfinance as yf
import numpy as np

# Download Apple stock data
data = yf.download("AAPL", period="1y", auto_adjust=True)

# Extract AAPL close prices from MultiIndex DataFrame
close_prices = data["Close"]["AAPL"].dropna()

# Daily returns
returns = close_prices.pct_change().dropna()

# Average daily return
mean_return = returns.mean()

# Daily volatility
volatility = returns.std()

print(f"Mean Return: {mean_return:.6f}")
print(f"Daily Volatility: {volatility:.6f}")

# Current stock price
current_price = close_prices.iloc[-1]

# Generate random market shock
# Number of simulations
num_simulations = 1000

simulated_prices = []

for i in range(num_simulations):

    random_shock = np.random.normal()

    future_price = current_price * (
        1 + mean_return + volatility * random_shock
    )

    simulated_prices.append(future_price)

print(f"\nCurrent Price: ${current_price:.2f}")

print(f"\nLowest Simulated Price: ${min(simulated_prices):.2f}")
print(f"Highest Simulated Price: ${max(simulated_prices):.2f}")
print(f"Average Simulated Price: ${np.mean(simulated_prices):.2f}")
