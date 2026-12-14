from pathlib import Path
import sys
import pandas as pd
import pyarrow as pa
import pyarrow.dataset as ds

source = Path("data/global_stock_prices_2y.csv")
output = Path("data/global_stock_prices_2y_parquet")
expected_rows = 3_758_092

if not source.exists():
    raise SystemExit(f"FAIL: Source dataset not found: {source}")

if output.exists():
    raise SystemExit(
        f"STOP: Output already exists: {output}\n"
        "Nothing was overwritten. Inspect it before continuing."
    )

required = [
    "Date", "Symbol", "Company", "Exchange", "Country", "Currency",
    "Open", "High", "Low", "Close", "Volume"
]

print("Reading source in 200,000-row chunks...")
output.mkdir(parents=True)

rows_written = 0

try:
    for chunk_number, chunk in enumerate(
        pd.read_csv(
            source,
            chunksize=200_000,
            parse_dates=["Date"],
            dtype={
                "Symbol": "string",
                "Company": "string",
                "Exchange": "string",
                "Country": "string",
                "Currency": "string",
            },
        ),
        start=1,
    ):
        if list(chunk.columns) != required:
            raise ValueError(f"Unexpected columns: {list(chunk.columns)}")

        table = pa.Table.from_pandas(chunk, preserve_index=False)

        ds.write_dataset(
            table,
            base_dir=str(output),
            format="parquet",
            partitioning=["Country", "Exchange"],
            partitioning_flavor="hive",
            basename_template=f"chunk-{chunk_number:05d}-{{i}}.parquet",
            existing_data_behavior="overwrite_or_ignore",
            max_rows_per_file=250_000,
            max_rows_per_group=50_000,
            max_open_files=64,
        )

        rows_written += len(chunk)
        print(f"Chunk {chunk_number}: {rows_written:,} rows converted")

    dataset = ds.dataset(output, format="parquet", partitioning="hive")
    parquet_rows = dataset.count_rows()

    print("\n===== CONVERSION VERIFICATION =====")
    print(f"CSV rows read:       {rows_written:,}")
    print(f"Parquet rows found:  {parquet_rows:,}")
    print(f"Parquet files:       {len(list(output.rglob('*.parquet'))):,}")

    if rows_written != expected_rows or parquet_rows != expected_rows:
        raise RuntimeError("FAIL: Row counts do not match the expected dataset.")

    print("RESULT: PASS")
    print(f"Output: {output.resolve()}")

except Exception:
    print("\nCONVERSION FAILED. Original CSV was not modified.")
    raise
