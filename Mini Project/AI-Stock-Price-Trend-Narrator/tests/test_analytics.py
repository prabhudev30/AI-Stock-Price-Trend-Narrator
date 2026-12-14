import pandas as pd
from src.analytics import calculate_indicators, summarize_period, biggest_moves

def frame():
    dates = pd.bdate_range("2025-01-01", periods=25)
    close = [100 + i for i in range(25)]
    return pd.DataFrame({
        "date": dates, "symbol": "ABC", "open": close,
        "high": [x + 1 for x in close], "low": [x - 1 for x in close],
        "close": close, "volume": 1000
    })

def test_moving_average_is_calculated():
    result = calculate_indicators(frame())
    assert round(result.iloc[19]["ma_20"], 6) == 109.5

def test_first_daily_return_is_null():
    result = calculate_indicators(frame())
    assert pd.isna(result.iloc[0]["daily_return_pct"])

def test_period_summary_counts_rows():
    result = calculate_indicators(frame())
    assert summarize_period(result)["rows"] == 25

def test_biggest_moves_returns_requested_count():
    result = calculate_indicators(frame())
    assert len(biggest_moves(result, 3)) == 3

def test_empty_summary():
    assert summarize_period(pd.DataFrame()) == {"rows": 0}


def test_empty_period_edge_case():
    empty = pd.DataFrame(columns=[
        "date", "symbol", "open", "high", "low", "close", "volume"
    ])
    result = calculate_indicators(empty)
    assert result.empty
    assert "daily_return_pct" in result.columns
    assert summarize_period(result) == {"rows": 0}
    assert biggest_moves(result).empty


def test_sudden_fifty_percent_drop():
    data = pd.DataFrame({
        "date": pd.to_datetime(["2025-01-02", "2025-01-03", "2025-01-06"]),
        "symbol": ["ALPHA", "ALPHA", "ALPHA"],
        "open": [100.0, 50.0, 51.0],
        "high": [101.0, 51.0, 52.0],
        "low": [99.0, 49.0, 50.0],
        "close": [100.0, 50.0, 51.0],
        "volume": [1000, 2000, 1100],
    })
    result = calculate_indicators(data)
    assert result.iloc[1]["daily_return_pct"] == -50.0
    largest = biggest_moves(result, 1)
    assert len(largest) == 1
    assert largest.iloc[0]["daily_return_pct"] == -50.0

def test_same_ticker_on_different_exchanges_is_calculated_independently():
    data = pd.DataFrame({
        "date": pd.to_datetime([
            "2025-01-01", "2025-01-02",
            "2025-01-01", "2025-01-02",
        ]),
        "symbol": ["ABC", "ABC", "ABC", "ABC"],
        "exchange": ["NSE", "NSE", "NASDAQ", "NASDAQ"],
        "open": [100, 110, 200, 220],
        "high": [101, 111, 201, 221],
        "low": [99, 109, 199, 219],
        "close": [100, 110, 200, 220],
        "volume": [1000, 1000, 2000, 2000],
    })

    result = calculate_indicators(data)

    first_rows = result.groupby("exchange").first()
    assert first_rows.loc["NSE", "ma_20"] == 100
    assert first_rows.loc["NASDAQ", "ma_20"] == 200

    first_returns = result.groupby("exchange").head(1)
    assert first_returns["daily_return_pct"].isna().all()

    second_rows = result.groupby("exchange").tail(1)
    assert round(second_rows.set_index("exchange").loc["NSE", "daily_return_pct"], 6) == 10
    assert round(second_rows.set_index("exchange").loc["NASDAQ", "daily_return_pct"], 6) == 10
