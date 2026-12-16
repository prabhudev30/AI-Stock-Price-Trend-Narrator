import pandas as pd
import yfinance as yf
import os, time

source = "data/stock_directory_sources/nse_equity.csv"
output = "data/india_nse_stock_prices_2y.csv"
report = "data/india_nse_download_report.csv"

stocks = pd.read_csv(source)
stocks.columns = stocks.columns.str.strip()
stocks = stocks[stocks["SERIES"].astype(str).str.strip() == "EQ"].copy()
stocks["SYMBOL"] = stocks["SYMBOL"].astype(str).str.strip()
stocks["NAME OF COMPANY"] = stocks["NAME OF COMPANY"].astype(str).str.strip()

if os.path.exists(output):
    raise SystemExit("STOP: Output CSV already exists. No file overwritten.")

tickers = stocks["SYMBOL"].tolist()
names = dict(zip(stocks["SYMBOL"] + ".NS", stocks["NAME OF COMPANY"]))
success, failed = [], []

print("NSE stocks to process:", len(tickers))
print("Period: 2 years | Interval: daily")
print("Starting batch downloads...")

for start in range(0, len(tickers), 40):
    batch = [s + ".NS" for s in tickers[start:start+40]]
    try:
        data = yf.download(
            batch, period="2y", interval="1d",
            group_by="ticker", auto_adjust=False,
            progress=False, threads=True
        )

        rows = []
        for ticker in batch:
            try:
                if isinstance(data.columns, pd.MultiIndex):
                    if ticker in data.columns.get_level_values(0):
                        part = data[ticker].copy()
                    elif ticker in data.columns.get_level_values(1):
                        part = data.xs(ticker, axis=1, level=1).copy()
                    else:
                        failed.append((ticker, "No ticker data returned"))
                        continue
                else:
                    if len(batch) != 1:
                        failed.append((ticker, "Unexpected data format"))
                        continue
                    part = data.copy()

                required = ["Open", "High", "Low", "Close", "Volume"]
                if not all(c in part.columns for c in required):
                    failed.append((ticker, "Missing OHLCV columns"))
                    continue

                part = part[required].dropna(subset=["Close"])
                if part.empty:
                    failed.append((ticker, "No price rows"))
                    continue

                part = part.reset_index()
                part["Symbol"] = ticker
                part["Company"] = names.get(ticker, "")
                part["Exchange"] = "NSE"
                part["Country"] = "India"
                part = part.rename(columns={"Date": "Date"})
                rows.append(part[[
                    "Date", "Symbol", "Company", "Exchange", "Country",
                    "Open", "High", "Low", "Close", "Volume"
                ]])
                success.append(ticker)
            except Exception as e:
                failed.append((ticker, str(e)[:180]))

        if rows:
            combined = pd.concat(rows, ignore_index=True)
            combined.to_csv(
                output, mode="a",
                header=not os.path.exists(output),
                index=False
            )

    except Exception as e:
        for ticker in batch:
            failed.append((ticker, str(e)[:180]))

    print(
        f"Processed {min(start+40, len(tickers))}/{len(tickers)} | "
        f"successful: {len(success)} | failed: {len(failed)}",
        flush=True
    )
    time.sleep(1)

pd.DataFrame(failed, columns=["Symbol", "Reason"]).to_csv(report, index=False)

if os.path.exists(output):
    result = pd.read_csv(output)
    print("\nDOWNLOAD FINISHED")
    print("Successful symbols:", len(set(success)))
    print("Failed symbols:", len(failed))
    print("Total price rows:", len(result))
    print("CSV size:", os.path.getsize(output), "bytes")
    print("Date range:", result["Date"].min(), "to", result["Date"].max())
    print("Output:", output)
else:
    print("\nNo price data was saved.")

print("Failure report:", report)
