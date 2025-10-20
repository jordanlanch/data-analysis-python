"""Data visualization utilities."""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from typing import Optional

# Set style
sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)


def plot_distribution(
    df: pd.DataFrame,
    column: str,
    bins: int = 30,
    output_path: Optional[str | Path] = None,
) -> None:
    """
    Plot distribution histogram for a numeric column.

    Args:
        df: Input DataFrame
        column: Column to plot
        bins: Number of bins for histogram
        output_path: Path to save plot (optional)
    """
    plt.figure(figsize=(10, 6))
    plt.hist(df[column].dropna(), bins=bins, edgecolor="black", alpha=0.7)
    plt.title(f"Distribution of {column}", fontsize=14, fontweight="bold")
    plt.xlabel(column, fontsize=12)
    plt.ylabel("Frequency", fontsize=12)
    plt.grid(True, alpha=0.3)

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches="tight")
        print(f"Saved distribution plot to {output_path}")

    plt.close()


def plot_bar_chart(
    df: pd.DataFrame,
    column: str,
    top_n: int = 10,
    output_path: Optional[str | Path] = None,
) -> None:
    """
    Plot bar chart for categorical column.

    Args:
        df: Input DataFrame
        column: Column to plot
        top_n: Number of top categories to show
        output_path: Path to save plot (optional)
    """
    plt.figure(figsize=(12, 6))
    counts = df[column].value_counts().head(top_n)
    counts.plot(kind="bar", color="steelblue", edgecolor="black")
    plt.title(f"Top {top_n} {column}", fontsize=14, fontweight="bold")
    plt.xlabel(column, fontsize=12)
    plt.ylabel("Count", fontsize=12)
    plt.xticks(rotation=45, ha="right")
    plt.grid(True, alpha=0.3, axis="y")

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches="tight")
        print(f"Saved bar chart to {output_path}")

    plt.close()


def plot_scatter(
    df: pd.DataFrame,
    x_column: str,
    y_column: str,
    output_path: Optional[str | Path] = None,
) -> None:
    """
    Plot scatter plot for two numeric columns.

    Args:
        df: Input DataFrame
        x_column: X-axis column
        y_column: Y-axis column
        output_path: Path to save plot (optional)
    """
    plt.figure(figsize=(10, 6))
    plt.scatter(df[x_column], df[y_column], alpha=0.6, edgecolor="black")
    plt.title(f"{y_column} vs {x_column}", fontsize=14, fontweight="bold")
    plt.xlabel(x_column, fontsize=12)
    plt.ylabel(y_column, fontsize=12)
    plt.grid(True, alpha=0.3)

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches="tight")
        print(f"Saved scatter plot to {output_path}")

    plt.close()


def plot_correlation_heatmap(
    df: pd.DataFrame, output_path: Optional[str | Path] = None
) -> None:
    """
    Plot correlation heatmap for numeric columns.

    Args:
        df: Input DataFrame
        output_path: Path to save plot (optional)
    """
    numeric_df = df.select_dtypes(include=["number"])
    corr = numeric_df.corr()

    plt.figure(figsize=(12, 10))
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        square=True,
        linewidths=0.5,
        cbar_kws={"shrink": 0.8},
    )
    plt.title("Correlation Heatmap", fontsize=14, fontweight="bold")
    plt.tight_layout()

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches="tight")
        print(f"Saved correlation heatmap to {output_path}")

    plt.close()


def plot_time_series(
    df: pd.DataFrame,
    date_column: str,
    value_column: str,
    output_path: Optional[str | Path] = None,
) -> None:
    """
    Plot time series line chart.

    Args:
        df: Input DataFrame
        date_column: Date column name
        value_column: Value column to plot
        output_path: Path to save plot (optional)
    """
    df_plot = df.copy()
    df_plot[date_column] = pd.to_datetime(df_plot[date_column])
    df_plot = df_plot.sort_values(date_column)

    plt.figure(figsize=(14, 6))
    plt.plot(
        df_plot[date_column], df_plot[value_column], linewidth=2, color="steelblue"
    )
    plt.title(f"{value_column} over Time", fontsize=14, fontweight="bold")
    plt.xlabel("Date", fontsize=12)
    plt.ylabel(value_column, fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45, ha="right")

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches="tight")
        print(f"Saved time series plot to {output_path}")

    plt.close()


def plot_boxplot(
    df: pd.DataFrame,
    column: str,
    group_by: Optional[str] = None,
    output_path: Optional[str | Path] = None,
) -> None:
    """
    Plot boxplot for numeric column.

    Args:
        df: Input DataFrame
        column: Column to plot
        group_by: Optional grouping column
        output_path: Path to save plot (optional)
    """
    plt.figure(figsize=(10, 6))

    if group_by:
        df.boxplot(column=column, by=group_by, figsize=(12, 6))
        plt.title(f"{column} by {group_by}", fontsize=14, fontweight="bold")
    else:
        df.boxplot(column=column)
        plt.title(f"Boxplot of {column}", fontsize=14, fontweight="bold")

    plt.suptitle("")  # Remove default title
    plt.ylabel(column, fontsize=12)
    plt.grid(True, alpha=0.3)

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches="tight")
        print(f"Saved boxplot to {output_path}")

    plt.close()


def create_dashboard(
    df: pd.DataFrame, output_path: Optional[str | Path] = None
) -> None:
    """
    Create a comprehensive dashboard with multiple plots.

    Args:
        df: Input DataFrame
        output_path: Path to save plot (optional)
    """
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()

    if len(numeric_cols) < 2:
        print("Not enough numeric columns for dashboard")
        return

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle("Data Analysis Dashboard", fontsize=16, fontweight="bold")

    # Plot 1: Histogram
    axes[0, 0].hist(df[numeric_cols[0]].dropna(), bins=30, edgecolor="black")
    axes[0, 0].set_title(f"Distribution of {numeric_cols[0]}")
    axes[0, 0].set_xlabel(numeric_cols[0])
    axes[0, 0].set_ylabel("Frequency")
    axes[0, 0].grid(True, alpha=0.3)

    # Plot 2: Boxplot
    df.boxplot(column=numeric_cols[0], ax=axes[0, 1])
    axes[0, 1].set_title(f"Boxplot of {numeric_cols[0]}")

    # Plot 3: Scatter plot
    if len(numeric_cols) >= 2:
        axes[1, 0].scatter(df[numeric_cols[0]], df[numeric_cols[1]], alpha=0.6)
        axes[1, 0].set_title(f"{numeric_cols[1]} vs {numeric_cols[0]}")
        axes[1, 0].set_xlabel(numeric_cols[0])
        axes[1, 0].set_ylabel(numeric_cols[1])
        axes[1, 0].grid(True, alpha=0.3)

    # Plot 4: Correlation heatmap
    corr = df[numeric_cols].corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", ax=axes[1, 1])
    axes[1, 1].set_title("Correlation Matrix")

    plt.tight_layout()

    if output_path:
        plt.savefig(output_path, dpi=300, bbox_inches="tight")
        print(f"Saved dashboard to {output_path}")

    plt.close()
