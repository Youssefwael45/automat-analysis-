# 🧹 Smart Data Engine: Interactive CSV Analysis CLI

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0)

A menu-driven Python tool for exploratory data analysis (EDA).
You pick a CSV, and it cleans the data (types, duplicates, missing values), prints statistics and correlations, and draws charts.
You don't have to write any pandas code.

It ships with a **Glassdoor data-science jobs** dataset (salaries, ratings, locations) to explore.

## 🔄 Pipeline

```mermaid
flowchart LR
    A[📂 csv files/] --> B[load_data<br/>choose a dataset]
    B --> M{Main menu}
    M -->|1| C[clean_data<br/>drop ID cols · dedupe<br/>type inference · impute]
    M -->|2| D[show_statistics<br/>mean / median / std<br/>correlation heatmap]
    M -->|3| E[visualize_data<br/>scatter · line · bar<br/>histogram · pie]
    C --> M
    D --> M
    E --> M
```

## Features

- Load a CSV file from the local `csv files` folder
- Detect and optionally remove likely ID or index columns
- Remove duplicate rows
- Try automatic conversion of text columns to numeric or datetime types
- Fill missing numeric values with the median
- Fill missing text values with `Unknown`
- Show statistical summaries for numeric columns
- Generate a correlation matrix and correlation heatmap
- Create interactive visualizations from selected columns

## Included Visualizations

- Scatter plot
- Line chart
- Bar chart
- Histogram
- Pie chart

## Project Structure

```text
project/
|-- auto_analysis_functions.py
|-- main.py
|-- README.md
|-- .gitignore
`-- csv files/
    |-- eda_data.csv
    |-- glassdoor_jobs.csv
    `-- salary_data_cleaned.csv
```

## Requirements

- Python 3.9+
- `pandas`
- `numpy`
- `matplotlib`
- `seaborn`

Install dependencies with:

```bash
pip install pandas numpy matplotlib seaborn
```

## How To Run

From the project root:

```bash
python main.py
```

## How It Works

When the program starts:

1. It scans the `csv files` folder for available CSV files.
2. It asks you to choose one file by number.
3. It loads the selected dataset into a pandas DataFrame.
4. It shows a menu with the main analysis options.

Main menu:

- `1` Clean and standardize data
- `2` View statistics and correlation
- `3` Create interactive visualization
- `4` Exit

## Cleaning Logic

The cleaning process in `clean_data()` performs the following steps:

1. Detects possible ID, unnamed, or index columns.
2. Asks whether those columns should be removed.
3. Prints a data profile before cleaning.
4. Removes duplicate rows.
5. Attempts to convert object columns:
   - to datetime if most values match a datetime format
   - to numeric if most values are numeric
6. Removes fully empty rows.
7. Fills missing values:
   - numeric columns with the median
   - text columns with `Unknown`
8. Prints a data profile after cleaning.

## Statistics Output

The statistics view in `show_statistics()` provides:

- Mean
- Median
- Standard deviation
- Minimum
- Maximum
- Correlation matrix for numeric columns
- Heatmap visualization for correlations

## Visualization Flow

The visualization tool:

1. Shows all available columns and their data types.
2. Lets the user choose X and Y columns by number.
3. Lets the user choose a chart type.
4. Renders the chart using Matplotlib.

Notes:

- Scatter plots require both selected columns to be numeric.
- Histograms use only the X-axis column and require it to be numeric.
- Bar and pie charts require the Y-axis column to be numeric.
- Line charts sort values by the selected X-axis column before plotting.

## Files

### `main.py`

Program entry point. It loads the data and provides the command-line menu.

### `auto_analysis_functions.py`

Contains the main project logic:

- `load_data()`
- `clean_data(df)`
- `select_columns(df, ...)`
- `show_statistics(df)`
- `visualize_data(df)`

## Datasets

The repository currently includes these CSV files:

- `csv files/eda_data.csv`
- `csv files/glassdoor_jobs.csv`
- `csv files/salary_data_cleaned.csv`

These are used as sample input datasets for testing and exploration.

## Current Limitations

- The CSV folder path is hardcoded in `load_data()` to a local Windows path.
- The program is interactive only and does not support command-line arguments.
- There is no export feature for cleaned data or generated charts.
- Very large CSV files may be slower to visualize.
- Some console output contains encoding artifacts and can be cleaned up later.

## Suggested Improvements

- Replace the hardcoded CSV path with a relative project path
- Add a `requirements.txt`
- Add chart saving and cleaned-data export
- Improve input validation and error handling
- Fix console encoding for symbols and emoji output
- Add unit tests

## Author

Repository owner: `Youssefwael45`

---

## 👤 Author

**Youssef Wael Mahmoud**
[GitHub @Youssefwael45](https://github.com/Youssefwael45) · [LinkedIn](https://www.linkedin.com/in/youssef-wael-datascience)
