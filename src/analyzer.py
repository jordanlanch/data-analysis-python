"""Data analysis utilities."""

import pandas as pd
import numpy as np
from typing import Optional


def descriptive_statistics(df: pd.DataFrame, columns: Optional[list] = None) -> pd.DataFrame:
    """
    Calculate descriptive statistics for numeric columns.

    Args:
        df: Input DataFrame
        columns: Specific columns to analyze (None for all numeric)

    Returns:
        DataFrame with statistics
    """
    if columns:
        stats = df[columns].describe()
    else:
        stats = df.describe()

    print("\n=== Descriptive Statistics ===")
    print(stats)

    return stats


def correlation_analysis(df: pd.DataFrame, method: str = "pearson") -> pd.DataFrame:
    """
    Calculate correlation matrix for numeric columns.

    Args:
        df: Input DataFrame
        method: Correlation method ('pearson', 'spearman', 'kendall')

    Returns:
        Correlation matrix
    """
    numeric_df = df.select_dtypes(include=[np.number])
    corr = numeric_df.corr(method=method)

    print(f"\n=== Correlation Analysis ({method}) ===")
    print(corr)

    return corr


def value_counts_analysis(df: pd.DataFrame, column: str, top_n: int = 10) -> pd.Series:
    """
    Get value counts for a column.

    Args:
        df: Input DataFrame
        column: Column to analyze
        top_n: Number of top values to show

    Returns:
        Series with value counts
    """
    counts = df[column].value_counts().head(top_n)

    print(f"\n=== Top {top_n} values in '{column}' ===")
    print(counts)

    return counts


def group_analysis(
    df: pd.DataFrame, group_by: str | list, agg_dict: dict
) -> pd.DataFrame:
    """
    Perform grouped aggregation analysis.

    Args:
        df: Input DataFrame
        group_by: Column(s) to group by
        agg_dict: Dictionary of aggregations {column: function}

    Returns:
        Grouped DataFrame
    """
    grouped = df.groupby(group_by).agg(agg_dict)

    print(f"\n=== Group Analysis by {group_by} ===")
    print(grouped)

    return grouped


def time_series_analysis(
    df: pd.DataFrame, date_column: str, value_column: str, freq: str = "D"
) -> pd.DataFrame:
    """
    Perform time series analysis.

    Args:
        df: Input DataFrame
        date_column: Date column name
        value_column: Value column to analyze
        freq: Resampling frequency ('D', 'W', 'M', 'Y')

    Returns:
        Resampled time series DataFrame
    """
    df_ts = df.copy()
    df_ts[date_column] = pd.to_datetime(df_ts[date_column])
    df_ts = df_ts.set_index(date_column)

    # Resample and aggregate
    ts_result = df_ts[value_column].resample(freq).agg(["sum", "mean", "count"])

    print(f"\n=== Time Series Analysis (freq={freq}) ===")
    print(ts_result.head())

    return ts_result


def detect_outliers(
    df: pd.DataFrame, column: str, method: str = "iqr"
) -> tuple[pd.DataFrame, dict]:
    """
    Detect outliers in a numeric column.

    Args:
        df: Input DataFrame
        column: Column to analyze
        method: Detection method ('iqr' or 'zscore')

    Returns:
        Tuple of (outlier DataFrame, statistics dict)
    """
    if method == "iqr":
        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        outliers = df[(df[column] < lower) | (df[column] > upper)]

        stats = {
            "method": "IQR",
            "Q1": Q1,
            "Q3": Q3,
            "IQR": IQR,
            "lower_bound": lower,
            "upper_bound": upper,
            "outlier_count": len(outliers),
            "outlier_percentage": len(outliers) / len(df) * 100,
        }
    else:  # zscore
        z_scores = np.abs(
            (df[column] - df[column].mean()) / df[column].std()
        )
        outliers = df[z_scores > 3]

        stats = {
            "method": "Z-Score",
            "mean": df[column].mean(),
            "std": df[column].std(),
            "threshold": 3,
            "outlier_count": len(outliers),
            "outlier_percentage": len(outliers) / len(df) * 100,
        }

    print(f"\n=== Outlier Detection in '{column}' ===")
    print(f"Method: {stats['method']}")
    print(f"Outliers found: {stats['outlier_count']} ({stats['outlier_percentage']:.2f}%)")

    return outliers, stats


def missing_values_report(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate a report on missing values.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with missing value statistics
    """
    missing = pd.DataFrame(
        {
            "column": df.columns,
            "missing_count": df.isnull().sum().values,
            "missing_percentage": (df.isnull().sum() / len(df) * 100).values,
            "dtype": df.dtypes.values,
        }
    )

    missing = missing[missing["missing_count"] > 0].sort_values(
        "missing_count", ascending=False
    )

    print("\n=== Missing Values Report ===")
    print(missing)

    return missing
