from pathlib import Path
import pyarrow.dataset as ds
import pandas as pd
import streamlit as st

DATASET_PATH = Path(__file__).resolve().parent.parent / "data" / "global_stock_prices_2y_parquet"

@st.cache_resource
def get_dataset():
    if not DATASET_PATH.exists():
        raise FileNotFoundError(f"Historical dataset not found: {DATASET_PATH}")
    return ds.dataset(DATASET_PATH, format="parquet", partitioning="hive")

@st.cache_data
def get_catalog():
    dataset = get_dataset()
    table = dataset.to_table(columns=["Country", "Exchange", "Symbol", "Company", "Currency"])
    return table.to_pandas().drop_duplicates().sort_values(
        ["Country", "Exchange", "Symbol"]
    ).reset_index(drop=True)

def load_stock_history(country: str, exchange: str, symbol: str) -> pd.DataFrame:
    dataset = get_dataset()
    expression = (
        (ds.field("Country") == country)
        & (ds.field("Exchange") == exchange)
        & (ds.field("Symbol") == symbol)
    )
    table = dataset.to_table(filter=expression)
    frame = table.to_pandas()
    frame.columns = [column.lower() for column in frame.columns]
    return frame.sort_values("date").reset_index(drop=True)
