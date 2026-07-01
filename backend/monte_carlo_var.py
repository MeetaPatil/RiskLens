import yfinance as yf
import numpy as np

# Download data
data = yf.download("AAPL", period="1y", auto_adjust=True)

close_prices = data["Close"]["AAPL"].dropna()

returns = close_prices.pct_change().dropna()

mean_return = returns.mean()
volatility = returns.std()

current_price = close_prices.iloc[-1]

num_simulations = 10000
num_days = 30

final_prices = []

for _ in range(num_simulations):

    price = current_price

    for _ in range(num_days):

        shock = np.random.normal()

        price = price * (
            1 + mean_return + volatility * shock
        )

    final_prices.append(price)

# Convert to numpy array
final_prices = np.array(final_prices)

# Calculate losses
losses = current_price - final_prices

# 95% VaR
var_95 = np.percentile(losses, 95)

print(f"Current Price: ${current_price:.2f}")
print(f"30-Day Monte Carlo VaR (95%): ${var_95:.2f}")