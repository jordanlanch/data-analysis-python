"""Data cleaning utilities."""

import pandas as pd
import numpy as np
from typing import Optional, Literal


def remove_duplicates(df: pd.DataFrame, subset: Optional[list] = None) -> pd.DataFrame:
    """
    Remove duplicate rows from DataFrame.

    Args:
        df: Input DataFrame
        subset: Columns to consider for duplicates

    Returns:
        DataFrame without duplicates
    """
    initial_count = len(df)
    df_clean = df.drop_duplicates(subset=subset)
    removed = initial_count - len(df_clean)
    print(f"Removed {removed} duplicate rows")
    return df_clean


def handle_missing_values(
    df: pd.DataFrame,
    strategy: Literal["drop", "fill_zero", "fill_mean", "fill_median", "fill_mode"] = "drop",
    columns: Optional[list] = None,
) -> pd.DataFrame:
    """
    Handle missing values in DataFrame.

    Args:
        df: Input DataFrame
        strategy: Strategy for handling missing values
        columns: Specific columns to process (None for all)

    Returns:
        DataFrame with handled missing values
    """
    df_clean = df.copy()
    target_cols = columns or df.columns.tolist()

    missing_before = df_clean[target_cols].isnull().sum().sum()

    if strategy == "drop":
        df_clean = df_clean.dropna(subset=target_cols)
    elif strategy == "fill_zero":
        df_clean[target_cols] = df_clean[target_cols].fillna(0)
    elif strategy == "fill_mean":
        for col in target_cols:
            if pd.api.types.is_numeric_dtype(df_clean[col]):
                df_clean[col] = df_clean[col].fillna(df_clean[col].mean())
    elif strategy == "fill_median":
        for col in target_cols:
            if pd.api.types.is_numeric_dtype(df_clean[col]):
                df_clean[col] = df_clean[col].fillna(df_clean[col].median())
    elif strategy == "fill_mode":
        for col in target_cols:
            mode_val = df_clean[col].mode()[0] if not df_clean[col].mode().empty else None
            if mode_val is not None:
                df_clean[col] = df_clean[col].fillna(mode_val)

    missing_after = df_clean[target_cols].isnull().sum().sum()
    print(f"Handled {missing_before - missing_after} missing values using '{strategy}' strategy")

    return df_clean


def remove_outliers(
    df: pd.DataFrame, column: str, method: Literal["iqr", "zscore"] = "iqr", threshold: float = 1.5
) -> pd.DataFrame:
    """
    Remove outliers from a numeric column.

    Args:
        df: Input DataFrame
        column: Column name to process
        method: Method for outlier detection ('iqr' or 'zscore')
        threshold: Threshold for outlier detection (1.5 for IQR, 3 for zscore)

    Returns:
        DataFrame without outliers
    """
    df_clean = df.copy()
    initial_count = len(df_clean)

    if method == "iqr":
        Q1 = df_clean[column].quantile(0.25)
        Q3 = df_clean[column].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - threshold * IQR
        upper = Q3 + threshold * IQR
        df_clean = df_clean[(df_clean[column] >= lower) & (df_clean[column] <= upper)]
    elif method == "zscore":
        z_scores = np.abs((df_clean[column] - df_clean[column].mean()) / df_clean[column].std())
        df_clean = df_clean[z_scores < threshold]

    removed = initial_count - len(df_clean)
    print(f"Removed {removed} outliers from '{column}' using {method} method")

    return df_clean


def convert_dtypes(df: pd.DataFrame, dtype_map: dict) -> pd.DataFrame:
    """
    Convert column data types.

    Args:
        df: Input DataFrame
        dtype_map: Dictionary mapping column names to desired dtypes

    Returns:
        DataFrame with converted dtypes
    """
    df_clean = df.copy()

    for col, dtype in dtype_map.items():
        if col in df_clean.columns:
            try:
                df_clean[col] = df_clean[col].astype(dtype)
                print(f"Converted '{col}' to {dtype}")
            except Exception as e:
                print(f"Failed to convert '{col}' to {dtype}: {e}")

    return df_clean


def standardize_strings(df: pd.DataFrame, columns: Optional[list] = None) -> pd.DataFrame:
    """
    Standardize string columns (strip, lowercase).

    Args:
        df: Input DataFrame
        columns: Columns to process (None for all string columns)

    Returns:
        DataFrame with standardized strings
    """
    df_clean = df.copy()
    target_cols = columns or df_clean.select_dtypes(include=["object"]).columns.tolist()

    for col in target_cols:
        if col in df_clean.columns:
            df_clean[col] = df_clean[col].astype(str).str.strip().str.lower()

    print(f"Standardized {len(target_cols)} string columns")

    return df_clean
