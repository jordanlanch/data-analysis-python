# Data Analysis with Python

> **Official repo**: `http://100.109.222.14:3005/jordan/data-analysis-python.git` — self-hosted Gitea on the `homelab-dell` node (tailnet only). All work lives here. Historical origin: `github.com/jordanlanch/data-analysis-python`.

A comprehensive Python toolkit for data analysis, cleaning, and visualization using pandas, numpy, matplotlib, and seaborn.

## Features

- **Data Loading**: Support for CSV, Excel, and JSON formats
- **Data Cleaning**: Handle missing values, duplicates, outliers, and data types
- **Data Analysis**: Descriptive statistics, correlations, grouping, time series
- **Visualization**: Distributions, correlations, time series, dashboards
- **Modular Design**: Separate modules for loading, cleaning, analyzing, and visualizing
- **Production Ready**: Type hints, error handling, and comprehensive documentation

## Prerequisites

- Python 3.12 or higher
- uv package manager (recommended) or pip

## Installation

### Using uv (Recommended)

```bash
# Clone the repository
git clone <your-repo-url>
cd data-analysis-python

# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Install dependencies
uv pip install -e ".[dev]"
```

### Using pip

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install dependencies
pip install -e ".[dev]"
```

## Project Structure

```
data-analysis-python/
├── src/
│   ├── __init__.py
│   ├── loader.py          # Data loading utilities
│   ├── cleaner.py         # Data cleaning functions
│   ├── analyzer.py        # Analysis functions
│   ├── visualizer.py      # Visualization utilities
│   └── main.py            # Main analysis pipeline
├── data/
│   ├── raw/              # Raw data files (place your datasets here)
│   └── processed/        # Cleaned data outputs
├── notebooks/            # Jupyter notebooks for exploration
├── reports/              # Generated visualizations and reports
├── tests/                # Unit tests
├── .claude/              # Claude Code configuration
│   ├── CLAUDE.md         # Project context
│   ├── skills/           # Data analysis skills
│   └── commands/         # Custom commands
├── pyproject.toml        # Project configuration
└── README.md
```

## Usage

### Quick Start

Place your CSV file in the `data/raw/` directory and run:

```bash
python src/main.py data/raw/your_dataset.csv
```

This will:
1. Load and inspect the data
2. Clean the data (remove duplicates, handle missing values)
3. Perform statistical analysis
4. Generate visualizations
5. Save processed data and plots

### Programmatic Usage

```python
from loader import load_csv, inspect_data
from cleaner import remove_duplicates, handle_missing_values
from analyzer import descriptive_statistics, correlation_analysis
from visualizer import plot_distribution, plot_correlation_heatmap

# Load data
df = load_csv('data/raw/dataset.csv')

# Inspect
inspect_data(df)

# Clean
df = remove_duplicates(df)
df = handle_missing_values(df, strategy='fill_mean')

# Analyze
stats = descriptive_statistics(df)
corr = correlation_analysis(df)

# Visualize
plot_distribution(df, 'column_name', output_path='reports/dist.png')
plot_correlation_heatmap(df, output_path='reports/corr.png')
```

## Available Functions

### Data Loading (`loader.py`)

- `load_csv()`: Load CSV files with encoding support
- `load_excel()`: Load Excel files with sheet selection
- `load_json()`: Load JSON files
- `inspect_data()`: Quick data inspection

### Data Cleaning (`cleaner.py`)

- `remove_duplicates()`: Remove duplicate rows
- `handle_missing_values()`: Handle NaN values (drop, fill_zero, fill_mean, fill_median, fill_mode)
- `remove_outliers()`: Remove outliers using IQR or Z-score
- `convert_dtypes()`: Convert column data types
- `standardize_strings()`: Clean and standardize string columns

### Data Analysis (`analyzer.py`)

- `descriptive_statistics()`: Calculate mean, median, std, etc.
- `correlation_analysis()`: Compute correlation matrices
- `value_counts_analysis()`: Get value frequencies
- `group_analysis()`: Perform grouped aggregations
- `time_series_analysis()`: Resample and analyze time series
- `detect_outliers()`: Find outliers with statistics
- `missing_values_report()`: Generate missing value report

### Data Visualization (`visualizer.py`)

- `plot_distribution()`: Histogram for numeric columns
- `plot_bar_chart()`: Bar chart for categorical data
- `plot_scatter()`: Scatter plot for two numeric columns
- `plot_correlation_heatmap()`: Heatmap of correlations
- `plot_time_series()`: Line chart for time series
- `plot_boxplot()`: Boxplot for outlier visualization
- `create_dashboard()`: Multi-plot dashboard

## Examples

### Example 1: Basic Analysis

```python
import pandas as pd
from loader import load_csv
from analyzer import descriptive_statistics, correlation_analysis

# Load data
df = load_csv('data/raw/sales.csv')

# Analyze
stats = descriptive_statistics(df)
corr = correlation_analysis(df, method='pearson')

print(stats)
print(corr)
```

### Example 2: Data Cleaning Pipeline

```python
from loader import load_csv
from cleaner import (
    remove_duplicates,
    handle_missing_values,
    remove_outliers,
    standardize_strings
)

# Load
df = load_csv('data/raw/messy_data.csv')

# Clean
df = remove_duplicates(df)
df = handle_missing_values(df, strategy='fill_median')
df = remove_outliers(df, column='price', method='iqr')
df = standardize_strings(df, columns=['name', 'category'])

# Save
df.to_csv('data/processed/clean_data.csv', index=False)
```

### Example 3: Visualization

```python
from loader import load_csv
from visualizer import (
    plot_distribution,
    plot_correlation_heatmap,
    create_dashboard
)

df = load_csv('data/raw/dataset.csv')

# Create visualizations
plot_distribution(df, 'age', output_path='reports/age_dist.png')
plot_correlation_heatmap(df, output_path='reports/correlations.png')
create_dashboard(df, output_path='reports/dashboard.png')
```

## Development

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
# Format code
black .

# Lint code
ruff check .
```

### Jupyter Notebooks

```bash
# Install Jupyter
uv pip install jupyter

# Start Jupyter
jupyter notebook
```

## Claude Code Integration

This project includes Claude Code configuration:

- **Skills**: Expert data analysis knowledge in `.claude/skills/`
- **Commands**: Custom commands like `/analyze` for quick analysis
- **Context**: Project guidelines in `.claude/CLAUDE.md`

## Best Practices

1. **Always inspect data first** - Use `inspect_data()` before processing
2. **Handle missing values appropriately** - Choose strategy based on data
3. **Remove duplicates early** - Clean data before analysis
4. **Use vectorized operations** - Avoid Python loops with pandas
5. **Save intermediate results** - Export cleaned data for reuse
6. **Document assumptions** - Add comments for data decisions
7. **Version control data pipeline** - Track analysis steps

## Common Workflows

### Sales Analysis

```python
# Load sales data
df = load_csv('data/raw/sales.csv', parse_dates=['date'])

# Clean
df = remove_duplicates(df)
df = handle_missing_values(df, strategy='fill_zero', columns=['revenue'])

# Analyze by category
from analyzer import group_analysis
results = group_analysis(df, 'category', {'revenue': 'sum', 'quantity': 'mean'})

# Visualize
from visualizer import plot_bar_chart, plot_time_series
plot_bar_chart(df, 'category', output_path='reports/category_sales.png')
plot_time_series(df, 'date', 'revenue', output_path='reports/revenue_trend.png')
```

### Customer Analysis

```python
# Load customer data
df = load_csv('data/raw/customers.csv')

# Detect outliers in age
from analyzer import detect_outliers
outliers, stats = detect_outliers(df, 'age', method='iqr')
print(f"Found {len(outliers)} age outliers")

# Visualize age distribution
from visualizer import plot_distribution, plot_boxplot
plot_distribution(df, 'age', output_path='reports/age_dist.png')
plot_boxplot(df, 'age', output_path='reports/age_boxplot.png')
```

## Troubleshooting

### Import Errors

```
ModuleNotFoundError: No module named 'pandas'
```
Solution: Install dependencies with `uv pip install -e ".[dev]"`

### Memory Issues with Large Files

```python
# Read in chunks
import pandas as pd

chunks = []
for chunk in pd.read_csv('large_file.csv', chunksize=10000):
    # Process chunk
    processed = clean_data(chunk)
    chunks.append(processed)

df = pd.concat(chunks, ignore_index=True)
```

### Date Parsing Issues

```python
# Specify date format for faster parsing
df = load_csv('data.csv', parse_dates=['date'], date_format='%Y-%m-%d')
```

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Make changes and add tests
4. Format code: `black .`
5. Run tests: `pytest`
6. Commit: `git commit -m 'feat: add new feature'`
7. Push: `git push origin feature/my-feature`
8. Open a Pull Request

## License

MIT

## Resources

- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/contents.html)
- [Seaborn Documentation](https://seaborn.pydata.org/)
- [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/)

## Support

For issues and questions:
- Open an issue on GitHub
- Check the documentation
- Review example notebooks in `notebooks/`
