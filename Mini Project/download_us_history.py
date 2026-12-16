import pandas as pd
import yfinance as yf
import time
from pathlib import Path

base = Path("data")
tickers = pd.read_csv(base / "us_stock_ticker_list.csv", dtype=str)
output = base / "us_stock_prices_2y.csv"
failures = base / "us_stock_download_report.csv"

if output.exists():
    raise SystemExit(f"STOP: {output} already exists. Protecting existing data.")

batch_size = 20
successful = 0
failed = []

print("US STOCK DOWNLOAD STARTING")
print("Tickers:", len(tickers))
print("Batch size:", batch_size)
print("Period: 2 years")

for start in range(0, len(tickers), batch_size):
    batch = tickers.iloc[start:start + batch_size]
    symbols = batch["Symbol"].tolist()

    try:
        data = yf.download(
            symbols,
            period="2y",
            interval="1d",
            group_by="ticker",
            auto_adjust=False,
            actions=False,
            threads=True,
            progress=False,
            timeout=30
        )

        rows = []
        for _, stock in batch.iterrows():
            symbol = stock["Symbol"]
            try:
                if isinstance(data.columns, pd.MultiIndex):
                    if symbol not in data.columns.get_level_values(0):
                        raise ValueError("No price data returned")
                    prices = data[symbol].copy()
                else:
                    prices = data.copy()

                prices = prices.dropna(subset=["Close"])
                if prices.empty:
                    raise ValueError("No valid closing prices")

                prices = prices.reset_index()
                prices["Symbol"] = symbol
                prices["Company"] = stock["Security Name"]
                prices["Exchange"] = stock["Exchange"]
                prices["Country"] = "USA"
                prices["Currency"] = "USD"

                rows.append(prices)
                successful += 1

            except Exception as e:
                failed.append({"Symbol": symbol, "Error": str(e)})

        if rows:
            combined = pd.concat(rows, ignore_index=True)
            combined = combined.rename(columns={"Date": "Date"})
            columns = [
                "Date", "Symbol", "Company", "Exchange", "Country",
                "Currency", "Open", "High", "Low", "Close", "Volume"
            ]
            combined = combined[[c for c in columns if c in combined.columns]]
            combined.to_csv(
                output,
                mode="a",
                index=False,
                header=not output.exists()
            )

    except Exception as e:
        for symbol in symbols:
            failed.append({"Symbol": symbol, "Error": str(e)})

    if failed:
        pd.DataFrame(failed).to_csv(failures, index=False)

    done = min(start + batch_size, len(tickers))
    print(
        f"Processed {done}/{len(tickers)} | "
        f"successful: {successful} | failed: {len(failed)}",
        flush=True
    )
    time.sleep(2)

print("\nUS DOWNLOAD FINISHED")
print("Successful tickers:", successful)
print("Failed tickers:", len(failed))
print("Output:", output)
if output.exists():
    print("CSV size:", output.stat().st_size, "bytes")
