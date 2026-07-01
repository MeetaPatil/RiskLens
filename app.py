from flask import Flask, render_template, request
import yfinance as yf
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        try:
            tickers = request.form["tickers"].upper().split(",")
            tickers = [t.strip() for t in tickers]

            data = yf.download(
                tickers,
                period="1y",
                auto_adjust=True
            )

            close = data["Close"]

            returns = close.pct_change().dropna()

            portfolio_returns = returns.mean(axis=1)

            # =====================
            # RISK METRICS
            # =====================

            volatility = round(
                portfolio_returns.std() * 100,
                2
            )

            var95 = round(
                np.percentile(
                    portfolio_returns,
                    5
                ) * 100,
                2
            )

            threshold = np.percentile(
                portfolio_returns,
                5
            )

            es95 = round(
                portfolio_returns[
                    portfolio_returns <= threshold
                ].mean() * 100,
                2
            )

            risk_free_rate = 0.05 / 252

            sharpe_ratio = round(
                (
                    portfolio_returns.mean()
                    - risk_free_rate
                )
                /
                portfolio_returns.std(),
                2
            )

            current_price = round(
                float(close.iloc[-1].mean()),
                2
            )

            # =====================
            # PRICE HISTORY CHART
            # =====================

            fig = go.Figure()

            for stock in close.columns:

                fig.add_trace(
                    go.Scatter(
                        x=close.index,
                        y=close[stock],
                        mode="lines",
                        name=stock
                    )
                )

            fig.update_layout(
                title="Portfolio Price History",
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="white")
            )

            chart = fig.to_html(
                full_html=False
            )

            # =====================
            # CORRELATION HEATMAP
            # =====================

            corr = returns.corr()

            heatmap = px.imshow(
                corr,
                text_auto=True,
                color_continuous_scale="RdPu",
                title="Portfolio Correlation Matrix"
            )

            heatmap.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="white")
            )

            heatmap_chart = heatmap.to_html(
                full_html=False
            )

            # =====================
            # PORTFOLIO ALLOCATION
            # =====================

            weights = np.repeat(
                1 / len(tickers),
                len(tickers)
            )

            pie = px.pie(
                names=tickers,
                values=weights,
                title="Portfolio Allocation"
            )

            allocation_chart = pie.to_html(
                full_html=False
            )

            # =====================
            # MONTE CARLO
            # =====================

            days = 30
            simulations = 100

            mean_return = portfolio_returns.mean()
            daily_vol = portfolio_returns.std()

            simulation_results = np.zeros(
                (days, simulations)
            )

            for sim in range(simulations):

                prices = [current_price]

                for day in range(days):

                    shock = np.random.normal(
                        mean_return,
                        daily_vol
                    )

                    next_price = prices[-1] * (
                        1 + shock
                    )

                    prices.append(next_price)

                simulation_results[:, sim] = prices[1:]

            mc_fig = go.Figure()

            for i in range(simulations):

                mc_fig.add_trace(
                    go.Scatter(
                        y=simulation_results[:, i],
                        mode="lines",
                        line=dict(width=1),
                        showlegend=False
                    )
                )

            mc_fig.update_layout(
                title="30-Day Monte Carlo Forecast",
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="white")
            )

            mc_chart = mc_fig.to_html(
                full_html=False
            )

            forecast_prices = simulation_results[-1]

            best_case = round(
                float(np.max(forecast_prices)),
                2
            )

            worst_case = round(
                float(np.min(forecast_prices)),
                2
            )

            expected_price = round(
                float(np.mean(forecast_prices)),
                2
            )

            # =====================
            # AI INSIGHT
            # =====================

            if volatility < 1:
                risk_level = "Low Risk"
            elif volatility < 2:
                risk_level = "Moderate Risk"
            else:
                risk_level = "High Risk"

            insight = (
                f"Portfolio Risk Level: {risk_level}\n\n"
                f"Portfolio Volatility: {volatility}%\n\n"
                f"Sharpe Ratio: {sharpe_ratio}\n\n"
                f"VaR suggests potential daily losses of {abs(var95)}%.\n\n"
                f"Expected Shortfall indicates losses may reach {abs(es95)}% "
                f"during extreme market conditions."
            )

            result = {
                "ticker": ", ".join(tickers),
                "price": current_price,
                "volatility": volatility,
                "var": var95,
                "es": es95,
                "sharpe": sharpe_ratio,
                "chart": chart,
                "heatmap": heatmap_chart,
                "allocation": allocation_chart,
                "mc_chart": mc_chart,
                "best_case": best_case,
                "worst_case": worst_case,
                "expected_price": expected_price,
                "insight": insight
            }

        except Exception as e:
            print("ERROR:", e)

    return render_template(
        "index.html",
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)