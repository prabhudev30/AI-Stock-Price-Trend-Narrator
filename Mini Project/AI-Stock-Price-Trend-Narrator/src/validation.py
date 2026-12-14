from __future__ import annotations

import numpy as np
import pandas as pd

REQUIRED_COLUMNS = ["date", "symbol", "open", "high", "low", "close", "volume"]
OPTIONAL_COLUMNS = ["company", "exchange", "country", "currency"]
PRICE_COLUMNS = ["open", "high", "low", "close"]


class DataValidationError(ValueError):
    """Raised when uploaded stock data is invalid."""


def validate_stock_data(frame: pd.DataFrame, min_rows: int = 1) -> pd.DataFrame:
    if frame is None or frame.empty:
        raise DataValidationError("The uploaded CSV is empty.")

    df = frame.copy()
    df.columns = [str(column).strip().lower() for column in df.columns]

    if len(df.columns) != len(set(df.columns)):
        raise DataValidationError("Column names must be unique.")

    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        raise DataValidationError("Missing required columns: " + ", ".join(missing))

    if len(df) < min_rows:
        raise DataValidationError(
            f"At least {min_rows} rows are required; found {len(df)}."
        )

    retained_columns = REQUIRED_COLUMNS + [
        column for column in OPTIONAL_COLUMNS if column in df.columns
    ]
    df = df[retained_columns].copy()

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    if df["date"].isna().any():
        raise DataValidationError(
            "Some dates are blank or invalid. Correct them and upload again."
        )

    df["symbol"] = df["symbol"].astype("string").str.strip().str.upper()
    if df["symbol"].isna().any() or df["symbol"].eq("").any():
        raise DataValidationError("Every row must have a non-empty stock symbol.")

    for column in OPTIONAL_COLUMNS:
        if column in df.columns:
            df[column] = df[column].astype("string").str.strip()
            if df[column].isna().any() or df[column].eq("").any():
                raise DataValidationError(
                    f"Every row must have a non-empty {column} value."
                )

    for column in PRICE_COLUMNS + ["volume"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")
        values = df[column].to_numpy(dtype=np.float64, copy=False)
        if not np.isfinite(values).all():
            raise DataValidationError(
                f"{column.capitalize()} values must be finite numbers."
            )

    for column in PRICE_COLUMNS:
        if (df[column] <= 0).any():
            raise DataValidationError("OHLC prices must be greater than zero.")

    if (df["volume"] < 0).any():
        raise DataValidationError("Volume cannot be negative.")

    if (df["high"] < df["open"]).any() or (df["high"] < df["close"]).any() or (df["high"] < df["low"]).any():
        raise DataValidationError(
            "High must be at least as large as open, close and low."
        )

    if (df["low"] > df["open"]).any() or (df["low"] > df["close"]).any() or (df["low"] > df["high"]).any():
        raise DataValidationError(
            "Low must be no greater than open, close and high."
        )

    duplicate_columns = ["date", "symbol"]
    if "exchange" in df.columns:
        duplicate_columns.insert(1, "exchange")

    df = df.drop_duplicates(subset=duplicate_columns, keep="last")

    sort_columns = ["symbol", "date"]
    if "exchange" in df.columns:
        sort_columns.insert(0, "exchange")

    return df.sort_values(sort_columns).reset_index(drop=True)
