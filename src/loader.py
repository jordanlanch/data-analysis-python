"""Data loading utilities."""

import pandas as pd
from pathlib import Path
from typing import Optional


def load_csv(
    filepath: str | Path,
    encoding: str = "utf-8",
    parse_dates: Optional[list] = None,
    **kwargs,
) -> pd.DataFrame:
    """
    Load data from a CSV file.

    Args:
        filepath: Path to the CSV file
        encoding: File encoding (default: utf-8)
        parse_dates: List of columns to parse as dates
        **kwargs: Additional arguments for pd.read_csv

    Returns:
        DataFrame with loaded data
    """
    df = pd.read_csv(filepath, encoding=encoding, parse_dates=parse_dates, **kwargs)
    print(f"Loaded {len(df)} rows and {len(df.columns)} columns from {filepath}")
    return df


def load_excel(
    filepath: str | Path, sheet_name: str | int = 0, **kwargs
) -> pd.DataFrame:
    """
    Load data from an Excel file.

    Args:
        filepath: Path to the Excel file
        sheet_name: Name or index of sheet to load
        **kwargs: Additional arguments for pd.read_excel

    Returns:
        DataFrame with loaded data
    """
    df = pd.read_excel(filepath, sheet_name=sheet_name, **kwargs)
    print(f"Loaded {len(df)} rows and {len(df.columns)} columns from {filepath}")
    return df


def load_json(filepath: str | Path, orient: str = "records", **kwargs) -> pd.DataFrame:
    """
    Load data from a JSON file.

    Args:
        filepath: Path to the JSON file
        orient: JSON structure orientation
        **kwargs: Additional arguments for pd.read_json

    Returns:
        DataFrame with loaded data
    """
    df = pd.read_json(filepath, orient=orient, **kwargs)
    print(f"Loaded {len(df)} rows and {len(df.columns)} columns from {filepath}")
    return df


def inspect_data(df: pd.DataFrame) -> dict:
    """
    Quick inspection of a DataFrame.

    Args:
        df: DataFrame to inspect

    Returns:
        Dictionary with inspection results
    """
    inspection = {
        "shape": df.shape,
        "columns": df.columns.tolist(),
        "dtypes": df.dtypes.to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "duplicates": df.duplicated().sum(),
        "memory_usage_mb": df.memory_usage(deep=True).sum() / 1024**2,
    }

    print("\n=== Data Inspection ===")
    print(f"Shape: {inspection['shape']}")
    print(f"Columns: {', '.join(inspection['columns'])}")
    print(f"Missing values: {sum(inspection['missing_values'].values())} total")
    print(f"Duplicates: {inspection['duplicates']}")
    print(f"Memory usage: {inspection['memory_usage_mb']:.2f} MB")

    return inspection
