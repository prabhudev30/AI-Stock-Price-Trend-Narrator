from __future__ import annotations

import pandas as pd
import numpy as np


def calculate_indicators(data: pd.DataFrame) -> pd.DataFrame:
    """Calculate indicators independently for each stock and exchange."""
    if data.empty:
        result = data.copy()
        for column in [
            "daily_return_pct",
            "ma_20",
            "daily_range_pct",
            "rolling_volatility_20",
        ]:
            result[column] = pd.Series(index=result.index, dtype="float64")
        return result

    group_columns = ["symbol"]
    if "exchange" in data.columns:
        group_columns.insert(0, "exchange")

    result = data.sort_values(group_columns + ["date"]).copy()

    group_key = group_columns[0] if len(group_columns) == 1 else group_columns
    grouped = result.groupby(group_key, group_keys=False, sort=False)

    result["daily_return_pct"] = grouped["close"].pct_change() * 100
    result["ma_20"] = grouped["close"].transform(
        lambda series: series.rolling(window=20, min_periods=1).mean()
    )
    result["daily_range_pct"] = (
        (result["high"] - result["low"]) / result["close"]
    ) * 100
    result["rolling_volatility_20"] = grouped["daily_return_pct"].transform(
        lambda series: series.rolling(window=20, min_periods=2).std()
    )

    return result


def summarize_period(data: pd.DataFrame) -> dict:
    if data.empty:
        return {"rows": 0}

    ordered = data.sort_values("date")
    first_close = float(ordered.iloc[0]["close"])
    last_close = float(ordered.iloc[-1]["close"])
    returns = ordered["daily_return_pct"].dropna()

    return {
        "rows": int(len(ordered)),
        "start_date": ordered["date"].min().date().isoformat(),
        "end_date": ordered["date"].max().date().isoformat(),
        "first_close": first_close,
        "last_close": last_close,
        "period_change_pct": (
            ((last_close / first_close) - 1) * 100 if first_close else None
        ),
        "average_daily_return_pct": (
            float(returns.mean()) if not returns.empty else None
        ),
        "daily_return_volatility_pct": (
            float(returns.std()) if len(returns) > 1 else None
        ),
        "highest_close": float(ordered["close"].max()),
        "lowest_close": float(ordered["close"].min()),
        "average_volume": float(ordered["volume"].mean()),
    }


def biggest_moves(data: pd.DataFrame, count: int = 5) -> pd.DataFrame:
    if data.empty or "daily_return_pct" not in data.columns:
        return data.copy()

    valid = data.dropna(subset=["daily_return_pct"]).copy()
    if valid.empty:
        return valid

    valid["absolute_move"] = valid["daily_return_pct"].abs()
    return valid.nlargest(count, "absolute_move").drop(columns=["absolute_move"])
