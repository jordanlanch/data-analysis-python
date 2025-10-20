"""Main script for data analysis."""

import sys
from pathlib import Path

from loader import load_csv, inspect_data
from cleaner import remove_duplicates, handle_missing_values
from analyzer import (
    descriptive_statistics,
    correlation_analysis,
    missing_values_report,
)
from visualizer import (
    plot_distribution,
    plot_correlation_heatmap,
    create_dashboard,
)


def main(filepath: str) -> None:
    """
    Run complete data analysis pipeline.

    Args:
        filepath: Path to the dataset
    """
    print("=" * 60)
    print("DATA ANALYSIS PIPELINE")
    print("=" * 60)

    # 1. Load data
    print("\n[1/6] Loading data...")
    df = load_csv(filepath)

    # 2. Initial inspection
    print("\n[2/6] Inspecting data...")
    inspect_data(df)

    # 3. Data cleaning
    print("\n[3/6] Cleaning data...")
    df = remove_duplicates(df)
    df = handle_missing_values(df, strategy="drop")

    # 4. Analysis
    print("\n[4/6] Analyzing data...")
    descriptive_statistics(df)
    correlation_analysis(df)
    missing_values_report(df)

    # 5. Visualization
    print("\n[5/6] Creating visualizations...")
    output_dir = Path("reports")
    output_dir.mkdir(exist_ok=True)

    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()

    if numeric_cols:
        # Distribution plot for first numeric column
        plot_distribution(df, numeric_cols[0], output_path=output_dir / "distribution.png")

        # Correlation heatmap
        if len(numeric_cols) > 1:
            plot_correlation_heatmap(df, output_path=output_dir / "correlation.png")

        # Dashboard
        create_dashboard(df, output_path=output_dir / "dashboard.png")

    # 6. Save processed data
    print("\n[6/6] Saving results...")
    processed_path = Path("data/processed") / "cleaned_data.csv"
    processed_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(processed_path, index=False)
    print(f"Saved processed data to {processed_path}")

    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE!")
    print("=" * 60)
    print(f"\nVisualization files saved to: {output_dir.absolute()}")
    print(f"Processed data saved to: {processed_path.absolute()}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python src/main.py <path_to_dataset.csv>")
        sys.exit(1)

    filepath = sys.argv[1]

    if not Path(filepath).exists():
        print(f"Error: File '{filepath}' not found")
        sys.exit(1)

    main(filepath)
