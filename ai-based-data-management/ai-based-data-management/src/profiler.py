"""Automatic data profiling: shape, types, missing values, duplicates, stats."""
import pandas as pd


def profile(df: pd.DataFrame) -> dict:
    missing = df.isna().sum()
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "duplicate_rows": int(df.duplicated().sum()),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "missing_values": {c: int(v) for c, v in missing.items() if v > 0},
        "missing_percent": {c: round(v / len(df) * 100, 2)
                            for c, v in missing.items() if v > 0},
        "numeric_summary": df.describe().round(2).to_dict(),
    }


def print_profile(p: dict) -> None:
    print(f"Rows: {p['rows']} | Columns: {p['columns']} | Duplicates: {p['duplicate_rows']}")
    print("Missing values:", p["missing_values"] or "None")
