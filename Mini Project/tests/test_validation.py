import pandas as pd
import pytest
from src.validation import validate_stock_data, DataValidationError

def sample():
    return pd.DataFrame({
        "date": ["2025-01-01"], "symbol": ["abc"], "open": [10],
        "high": [12], "low": [9], "close": [11], "volume": [100]
    })

def test_valid_data_normalizes_symbol():
    result = validate_stock_data(sample())
    assert result.loc[0, "symbol"] == "ABC"

def test_empty_data_rejected():
    with pytest.raises(DataValidationError):
        validate_stock_data(pd.DataFrame())

def test_missing_column_rejected():
    with pytest.raises(DataValidationError):
        validate_stock_data(sample().drop(columns=["volume"]))

def test_invalid_date_rejected():
    df = sample()
    df.loc[0, "date"] = "not-a-date"
    with pytest.raises(DataValidationError):
        validate_stock_data(df)

def test_negative_volume_rejected():
    df = sample()
    df.loc[0, "volume"] = -1
    with pytest.raises(DataValidationError):
        validate_stock_data(df)

def test_inconsistent_high_low_rejected():
    df = sample()
    df.loc[0, "high"] = 8
    with pytest.raises(DataValidationError):
        validate_stock_data(df)

def test_duplicate_symbol_date_collapsed():
    df = pd.concat([sample(), sample()], ignore_index=True)
    assert len(validate_stock_data(df)) == 1

def test_non_numeric_close_rejected():
    df = sample()
    df["close"] = df["close"].astype(object)
    df.loc[0, "close"] = "oops"
    with pytest.raises(DataValidationError):
        validate_stock_data(df)
