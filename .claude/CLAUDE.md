# Data Analysis with Python

## Project Overview
A Python-based data analysis toolkit for loading, cleaning, analyzing, and visualizing datasets using pandas, numpy, and matplotlib.

## Tech Stack
- **Language**: Python 3.12+
- **Package Manager**: uv (modern Python package manager)
- **Core Libraries**: pandas, numpy, matplotlib, seaborn
- **Testing**: pytest
- **Formatting**: black, ruff

## Project Structure
```
data-analysis-python/
├── src/
│   ├── __init__.py
│   ├── loader.py          # Data loading utilities
│   ├── cleaner.py         # Data cleaning functions
│   ├── analyzer.py        # Analysis functions
│   └── visualizer.py      # Visualization utilities
├── data/                  # Sample datasets
│   ├── raw/              # Raw data files
│   └── processed/        # Cleaned data
├── notebooks/            # Jupyter notebooks
├── reports/              # Generated reports and plots
├── tests/                # Test files
├── .claude/              # Claude Code configuration
├── pyproject.toml        # Project configuration
└── README.md
```

## Key Commands
- `uv venv` - Create virtual environment
- `source .venv/bin/activate` - Activate venv (Linux/Mac)
- `uv pip install -r requirements.txt` - Install dependencies
- `python src/main.py` - Run analysis
- `pytest` - Run tests
- `ruff check .` - Lint code
- `black .` - Format code

## Code Style & Conventions
- Follow PEP 8 style guide
- Use type hints for function parameters and returns
- Docstrings for all public functions (Google style)
- Descriptive variable names
- Keep functions small and focused
- Use pandas vectorized operations (avoid loops)

## Data Workflow
1. **Load**: Read data from CSV/Excel/JSON
2. **Inspect**: Check shape, dtypes, missing values
3. **Clean**: Handle nulls, duplicates, outliers
4. **Transform**: Create features, aggregate, filter
5. **Analyze**: Calculate statistics, correlations
6. **Visualize**: Create plots and charts
7. **Report**: Export results and insights

## Environment Variables
```env
DATA_DIR=./data
OUTPUT_DIR=./reports
LOG_LEVEL=INFO
```

## Development Guidelines
- Always inspect data before processing
- Handle missing values appropriately
- Validate data types early
- Use appropriate visualizations
- Save intermediate results
- Document assumptions and decisions
- Test with sample data first

## Common Operations
- Data loading: Use `pd.read_csv()` with proper parameters
- Missing values: `df.fillna()` or `df.dropna()`
- Grouping: `df.groupby().agg()`
- Plotting: Set figure size, title, labels, save to file
- Memory: Use chunks for large files

## Repository Etiquette
- **Branch naming**: `feature/description`, `fix/description`
- **Commit format**: `type(scope): description`
  - Types: feat, fix, docs, refactor, test, chore
- **PR requirements**: Tests passing, black formatted
- Include data samples (not large datasets)
