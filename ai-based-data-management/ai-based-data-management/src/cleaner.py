"""Smart data cleaning: type inference, imputation, duplicate removal."""
import numpy as np
import pandas as pd
from sklearn.impute import KNNImputer


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = (df.columns.str.strip().str.lower()
                  .str.replace(r"[^a-z0-9]+", "_", regex=True).str.strip("_"))
    return df


def infer_types(df: pd.DataFrame) -> pd.DataFrame:
    """Convert text columns that look numeric/date into proper types."""
    df = df.copy()
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip().replace({"nan": np.nan, "": np.nan})
        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.notna().sum() >= 0.8 * df[col].notna().sum() and df[col].notna().any():
            df[col] = converted
    return df


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    return df.drop_duplicates().reset_index(drop=True)


def impute_missing(df: pd.DataFrame, use_knn: bool = True) -> pd.DataFrame:
    """Numeric -> KNN imputation (ML) or median; categorical -> mode."""
    df = df.copy()
    num_cols = df.select_dtypes(include=np.number).columns.tolist()
    cat_cols = [c for c in df.columns if c not in num_cols]

    if num_cols and df[num_cols].isna().any().any():
        if use_knn and len(df) >= 5:
            imputer = KNNImputer(n_neighbors=min(3, len(df) - 1))
            df[num_cols] = imputer.fit_transform(df[num_cols])
        else:
            df[num_cols] = df[num_cols].fillna(df[num_cols].median())

    for col in cat_cols:
        if df[col].isna().any():
            mode = df[col].mode()
            df[col] = df[col].fillna(mode.iloc[0] if not mode.empty else "Unknown")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = standardize_columns(df)
    df = infer_types(df)
    df = remove_duplicates(df)
    df = impute_missing(df)
    return df
