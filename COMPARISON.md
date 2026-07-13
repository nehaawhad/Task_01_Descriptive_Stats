
# Comparison of Pure Python and Pandas Approaches

## Overview

This project analyzed the 2024 Facebook Political Ads dataset using two independent approaches: Pure Python and Pandas. The goal was to compute equivalent descriptive statistics and evaluate the differences between manual statistical computation and a library-based workflow.

## Agreement Between Results

The numeric statistics generated using Pure Python and Pandas were compared programmatically. The comparison included count, mean, minimum, maximum, standard deviation, and median.

The verification produced zero mismatched numeric columns, confirming that both approaches generated equivalent numerical results.

For standard deviation, the Pure Python implementation calculated population standard deviation by dividing the variance by the total number of observations. Pandas uses sample standard deviation by default with `ddof=1`. Therefore, `ddof=0` was explicitly used in Pandas during verification to ensure equivalent calculation methods.

## Type Inference Differences

The Pure Python approach required explicit decisions about missing values and numeric type detection. Values such as empty strings, `NA`, `N/A`, `null`, `None`, and `NaN` were manually classified as missing.

Some columns, including `spend`, `impressions`, and `estimated_audience_size`, contain range-like dictionary strings rather than individual numeric values. For example, spending values may be represented using lower and upper bounds. As a result, these columns were classified as categorical rather than numeric by the Pure Python type inference logic.

Pandas similarly loaded these complex columns using the `object` data type. This demonstrated that the apparent meaning of a column does not necessarily determine its computational data type.

## Pure Python Approach

The Pure Python implementation provided greater transparency into the statistical process. Mean, median, variance, and standard deviation were calculated manually. Missing-value handling and type inference also required explicit rules.

This approach required more code but made edge cases and analytical assumptions visible. It provided a stronger understanding of how descriptive statistics are computed beneath higher-level abstractions.

## Pandas Approach

Pandas significantly reduced the amount of code required for analysis. Functions such as `describe()`, `isnull()`, `nunique()`, and `value_counts()` provided concise methods for exploring the dataset.

However, Pandas also made several decisions automatically, including data type inference and the default standard deviation calculation. Without understanding these defaults, an analyst could produce results that differ from another implementation.

## Key Learning

The Pure Python approach was valuable for understanding the mechanics and assumptions behind descriptive statistics. Pandas was more concise and practical for exploratory analysis.

The most important lesson was that library-generated results should not be accepted without understanding the underlying defaults. The successful comparison between both implementations increased confidence that the numerical results were accurate and reproducible.
