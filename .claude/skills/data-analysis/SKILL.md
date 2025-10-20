# Data Analysis with Python Skill

**Description:** Expert skill for data analysis using Python, pandas, numpy, matplotlib, and modern data science tools.

## When to Use This Skill

Use this skill when:
- Analyzing datasets with pandas
- Creating visualizations with matplotlib/seaborn
- Performing statistical analysis
- Cleaning and transforming data
- Working with CSV, Excel, JSON data
- Building data pipelines
- Generating reports and insights

## Core Capabilities

### 1. Data Loading & Inspection
```python
import pandas as pd
import numpy as np

# Load data
df = pd.read_csv('data.csv')
df_excel = pd.read_excel('data.xlsx')
df_json = pd.read_json('data.json')

# Quick inspection
print(df.head())
print(df.info())
print(df.describe())
print(df.shape)
```

### 2. Data Cleaning
```python
# Handle missing values
df.dropna()  # Remove rows with NaN
df.fillna(0)  # Fill with value
df.fillna(df.mean())  # Fill with mean

# Remove duplicates
df.drop_duplicates()

# Data type conversion
df['column'] = df['column'].astype(int)
df['date'] = pd.to_datetime(df['date'])

# String operations
df['column'] = df['column'].str.strip()
df['column'] = df['column'].str.lower()
```

### 3. Data Transformation
```python
# Filtering
filtered = df[df['age'] > 18]
filtered = df[(df['age'] > 18) & (df['city'] == 'NYC')]

# Grouping and aggregation
grouped = df.groupby('category').agg({
    'sales': 'sum',
    'quantity': 'mean'
})

# Sorting
sorted_df = df.sort_values('date', ascending=False)

# Creating new columns
df['total'] = df['price'] * df['quantity']
df['year'] = df['date'].dt.year
```

### 4. Statistical Analysis
```python
# Basic statistics
mean = df['column'].mean()
median = df['column'].median()
std = df['column'].std()
corr = df.corr()

# Value counts
df['category'].value_counts()

# Correlation matrix
correlation_matrix = df.corr()
```

### 5. Data Visualization
```python
import matplotlib.pyplot as plt
import seaborn as sns

# Line plot
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['value'])
plt.title('Time Series')
plt.xlabel('Date')
plt.ylabel('Value')
plt.savefig('plot.png')
plt.close()

# Bar chart
df['category'].value_counts().plot(kind='bar')
plt.title('Category Distribution')
plt.savefig('bar_chart.png')
plt.close()

# Histogram
df['age'].hist(bins=20)
plt.title('Age Distribution')
plt.savefig('histogram.png')
plt.close()

# Scatter plot
plt.scatter(df['x'], df['y'])
plt.title('Correlation')
plt.savefig('scatter.png')
plt.close()

# Heatmap (correlation matrix)
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.savefig('heatmap.png')
plt.close()
```

### 6. Advanced Operations
```python
# Pivot tables
pivot = pd.pivot_table(
    df,
    values='sales',
    index='date',
    columns='category',
    aggfunc='sum'
)

# Merging dataframes
merged = pd.merge(df1, df2, on='id', how='inner')

# Time series operations
df['date'] = pd.to_datetime(df['date'])
df.set_index('date', inplace=True)
monthly = df.resample('M').sum()

# Window functions
df['rolling_avg'] = df['value'].rolling(window=7).mean()
```

## Best Practices

### Data Loading
- Always check data types after loading
- Inspect first/last rows and shape
- Check for missing values immediately
- Use appropriate encoding for CSV files
- Parse dates during loading when possible

### Memory Optimization
```python
# Read CSV in chunks for large files
chunks = pd.read_csv('large_file.csv', chunksize=10000)
for chunk in chunks:
    process(chunk)

# Optimize data types
df['category'] = df['category'].astype('category')
df['count'] = df['count'].astype('int32')  # instead of int64
```

### Code Organization
```python
# Separate concerns
def load_data(filepath):
    return pd.read_csv(filepath)

def clean_data(df):
    df = df.dropna()
    df = df.drop_duplicates()
    return df

def analyze_data(df):
    return df.groupby('category').agg({'sales': 'sum'})

# Main pipeline
def main():
    df = load_data('data.csv')
    df = clean_data(df)
    results = analyze_data(df)
    return results
```

### Visualization Best Practices
- Always set figure size: `plt.figure(figsize=(10, 6))`
- Add titles and labels
- Save plots with `plt.savefig()`
- Close figures to free memory: `plt.close()`
- Use appropriate color schemes
- Consider accessibility (colorblind-friendly palettes)

## Common Patterns

### Data Quality Report
```python
def data_quality_report(df):
    report = {
        'shape': df.shape,
        'missing_values': df.isnull().sum(),
        'duplicates': df.duplicated().sum(),
        'dtypes': df.dtypes,
        'memory_usage': df.memory_usage(deep=True).sum() / 1024**2
    }
    return report
```

### Outlier Detection
```python
def detect_outliers(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outliers = df[(df[column] < lower) | (df[column] > upper)]
    return outliers
```

### Export Results
```python
# To CSV
df.to_csv('results.csv', index=False)

# To Excel with multiple sheets
with pd.ExcelWriter('report.xlsx') as writer:
    df1.to_excel(writer, sheet_name='Summary')
    df2.to_excel(writer, sheet_name='Details')

# To JSON
df.to_json('results.json', orient='records')
```

## Required Libraries

```python
pandas>=2.2.0
numpy>=1.26.0
matplotlib>=3.8.0
seaborn>=0.13.0
openpyxl>=3.1.0  # for Excel support
```

## Environment Setup

```bash
# Using uv (recommended)
uv venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows
uv pip install pandas numpy matplotlib seaborn openpyxl

# Using pip
python -m venv venv
source venv/bin/activate
pip install pandas numpy matplotlib seaborn openpyxl
```

## Performance Tips

1. **Use vectorized operations** instead of loops
2. **Filter early** to reduce data size
3. **Use appropriate data types** (category, int32 instead of int64)
4. **Process in chunks** for large datasets
5. **Use inplace=True** when appropriate to save memory
6. **Cache results** for expensive computations

## Common Pitfalls

- **SettingWithCopyWarning**: Use `.copy()` when creating subset
- **Memory issues**: Process large files in chunks
- **Date parsing**: Always specify format for faster parsing
- **Mixed types**: Check and convert data types early
- **Index confusion**: Reset or set index explicitly
