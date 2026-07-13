
# Task 01: Descriptive Statistics

## Project Description

This project analyzes a real-world Facebook political advertising dataset associated with the 2024 United States presidential election.

The analysis implements descriptive statistics using two independent approaches:

1. Pure Python using only the Python standard library.
2. Pandas using the industry-standard DataFrame library.

The purpose of the project is to compare manual statistical computation with library-based analysis and verify that both approaches produce equivalent numerical results.

## Dataset

The dataset contains Facebook political advertisements associated with the 2024 U.S. presidential election. Each row represents an advertisement purchase by an organization where the advertisement may mention one or more presidential candidates.

The analyzed dataset contains 246,745 rows and 40 columns.

The dataset file is not included in this repository. Download the dataset from the course-provided Google Drive source and place the following file in the project directory:

`fb_ads_president_scored_anon.csv`

## Project Files

- `pure_python_stats.py` - Descriptive statistics using only the Python standard library.
- `pandas_stats.py` - Equivalent descriptive analysis using Pandas.
- `FINDINGS.md` - Narrative analysis of the major findings.
- `COMPARISON.md` - Comparison of the Pure Python and Pandas approaches.
- `requirements.txt` - Python dependencies.

## Analysis Performed

### Pure Python

The Pure Python script computes:

- Total row and column counts
- Missing values per column
- Dynamic data type inference
- Count, mean, minimum, maximum, standard deviation, and median for numeric columns
- Count, unique values, mode, mode frequency, and top five values for categorical columns

### Pandas

The Pandas script performs:

- Dataset shape and data type inspection
- `DataFrame.info()`
- Numeric and categorical summary statistics using `describe()`
- Missing-value counts and percentages
- Unique-value counts using `nunique()`
- Frequency analysis using `value_counts()`

## How to Run

### 1. Clone the Repository

Clone this repository and navigate to the project directory.

### 2. Install Dependencies

```bash
pip install -r requirements.txt
