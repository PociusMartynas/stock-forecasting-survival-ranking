import pandas as pd
import yfinance as yf

TICKERS = ["AAPL", "MSFT", "AMZN", "GOOGL", "META"]
START = "2010-01-01"
# Fixed end date, so the file names match the ones the notebook reads.
# The end date is exclusive: the data ends on 2026-10-05.
END = "2026-10-06"

for ticker in TICKERS:
    data = yf.download(tickers=ticker, start=START, end=END, interval="1d")
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)
    out_path = f"{ticker}_daily_2010_to_{END}.csv"
    data.to_csv(out_path)
    print(f"{ticker}: {len(data)} rows -> {out_path}")
