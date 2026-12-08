# Stock market analysis: forecasting, survival analysis and ranking

The dataset used in this project contains the daily prices (Open, High, Low, Close) and the trading volume of five large US technology stocks: Apple (AAPL), Microsoft (MSFT), Amazon (AMZN), Alphabet/Google (GOOGL) and Meta (META). It covers January 2010 to October 2026, about 4,200 trading days per stock. The project explores the data, tests statistical hypotheses and builds three simple models: a next-day price forecast, a time-to-big-gain model (survival analysis) and a daily ranking of the stocks.

The data comes from Yahoo Finance and was downloaded with the [yfinance](https://pypi.org/project/yfinance/) library (see `download_data.py`). The CSV files are not included in this repository: run `download_data.py` first to create them. Yahoo Finance adjusts past prices when new dividends are paid, so newly downloaded data can differ very slightly from the data used here.


## Goals
- Download the daily stock data with yfinance
- Perform EDA: statistical summaries, charts, anomalies and correlations
- Perform statistical inference: hypotheses, confidence intervals, z-tests and t-tests
- Build a generic time-series model that predicts the next day's price (the same model for all stocks)
- Build survival models for the time until a daily increase of 5% or more (the same model for all stocks)
- Build a ranking model that ranks the stocks by their possible daily gain
- Provide clear explanations, analyze the results and suggest improvements

# Summary

- The data is clean and adjusted for stock splits and dividends. All five stocks share the same trading calendar, and the only gap is the closure of the US markets after Hurricane Sandy in October 2012. META starts at its IPO on 18 May 2012.

- Exploratory data analysis showed that daily returns have fat tails and that volatility clusters (calm and turbulent periods alternate). The stocks move together to some extent (correlations of about 0.4 to 0.6). Prices are non-stationary while returns are stationary (ADF test), so the models work with returns. Returns are almost uncorrelated with their own past, but the size of moves is not (squared returns are autocorrelated), so the size of moves is easier to predict than their direction.

- Four hypotheses were tested with t-tests and z-tests, confidence intervals and Bonferroni-corrected p-values: all five stocks have a positive average daily return of about 0.1%, there is no general Monday effect (only AAPL is significant, and the effect is small), all four other stocks are significantly more volatile than MSFT (META is the most volatile), and gains of 5% or more happen more often than a normal model implies for four of the five stocks.

- Forecasting: linear regression, random forest, gradient boosting and their ensemble predict the next-day return, which is turned into a price (`close × (1 + predicted return)`). They were trained on 2010-2023 and tested on 2024-2026. All four are about as accurate as the naive forecast "tomorrow = today" (errors of 1.1% to 1.7% of the price). The ensemble, the final model, is slightly better than the naive forecast for four of the five stocks, but none of the five significance tests is significant (p-values 0.35 to 0.87), and its small edge rests largely on one day, 2025-04-09.

- Survival analysis: Kaplan-Meier curves show that the typical wait for a gain of 5% or more ranges from 47 trading days (META) to 113 (MSFT). A Cox model with two inputs (21-day volatility and the daily High-Low range) was trained on 2010-2019 and tested on 2020-2026. It rates which days are more likely to be followed soon by a big gain (C-index of 0.56 to 0.63). In all five stocks the higher-risk days were followed by a big gain within 30 days much more often than the lower-risk days (for AAPL 36% against 12%).

- Ranking: the models score each stock relative to the others each day and the stocks are sorted by the score. The models are close to a random order (average rank correlation of 0.013 to 0.026). The simple rule "yesterday's winner first" did better in 2024-2026 (top pick right 24.6% of the time against 20% by chance, adjusted p = 0.019), which is a hint of a small short-term momentum effect rather than a firm finding.

- Overall, the direction of these stocks' next-day moves is almost unpredictable from past prices, while the timing of large moves is partly predictable because volatility clusters. The models are honest baselines, not trading signals.

Made by Martynas Pocius
