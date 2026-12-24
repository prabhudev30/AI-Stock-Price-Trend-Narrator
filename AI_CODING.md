# AI Coding — Code + Bug Found and Fixed — Prabhudev B

## Task
In AI-48, calculate daily returns and volatility from historical closing prices, safely handling bad CSV data.

## Code written with AI assistance

```python
import pandas as pd

def add_daily_returns(df: pd.DataFrame) -> pd.DataFrame:
    """Add daily return % and rolling volatility to price history."""
    df = df.copy()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
    df = df.dropna(subset=["Date", "Close"]).sort_values("Date")
    df["DailyReturnPct"] = df["Close"].pct_change() * 100
    df["Volatility7D"] = df["DailyReturnPct"].rolling(7).std()
    return df
```

## Bug found
First version did not sort by date and did not convert `Close` to numeric. When a CSV had dates out of order or prices stored as text with commas (for example `1,245.50`), `pct_change()` produced wrong returns or `NaN`, so the chart and AI narration described a trend that did not match the data.

Example of the bug:
```python
# Buggy version
df["DailyReturnPct"] = df["Close"].pct_change() * 100  # unsorted, text prices
```

## How I found it
- Uploaded a test CSV with shuffled dates: returns jumped wrongly.
- Uploaded `invalid_test.csv` and `empty_test.csv` (kept in `Mini Project/`): app had to reject/handle them without crashing.
- Wrote automated tests; failing test showed expected return did not match output.

## Fix
1. Convert `Date` with `pd.to_datetime(..., errors="coerce")`.
2. Convert `Close` with `pd.to_numeric(..., errors="coerce")` after removing commas.
3. Drop rows where date or close is invalid.
4. Sort by date before `pct_change()`.
5. Re-run tests until green.

## Result
- Invalid/empty CSV files are handled with a clear message instead of a crash.
- Returns and volatility match manual calculation on sample data.
- Project test suite passes (24 passed locally earlier; 39 passed in T.I.M.E. re-check on 24 Dec 2026).

## What AI helped with, and what I did
AI suggested the pandas functions and test cases. I verified every number by hand on a small sample, chose the validation rules, and rejected AI suggestions that predicted future prices, because the project is educational only.
