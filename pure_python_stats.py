
import csv
import math
from collections import Counter

file_path = "fb_ads_president_scored_anon.csv"


def is_missing(value):
    if value is None:
        return True

    value = str(value).strip()

    return value == "" or value.lower() in {
        "na", "n/a", "null", "none", "nan"
    }


def parse_numeric(value):
    if is_missing(value):
        return None

    cleaned_value = str(value).strip()
    cleaned_value = cleaned_value.replace("$", "")
    cleaned_value = cleaned_value.replace(",", "")

    try:
        return float(cleaned_value)
    except ValueError:
        return None


def infer_column_type(rows, column):
    non_missing_values = [
        row[column]
        for row in rows
        if not is_missing(row[column])
    ]

    if not non_missing_values:
        return "empty"

    numeric_count = sum(
        parse_numeric(value) is not None
        for value in non_missing_values
    )

    if numeric_count / len(non_missing_values) == 1:
        return "numeric"

    return "categorical"


def compute_numeric_stats(values):
    numeric_values = []

    for value in values:
        parsed_value = parse_numeric(value)

        if parsed_value is not None:
            numeric_values.append(parsed_value)

    count = len(numeric_values)

    if count == 0:
        return {
            "count": 0,
            "mean": None,
            "min": None,
            "max": None,
            "std_dev": None,
            "median": None
        }

    mean = sum(numeric_values) / count
    minimum = min(numeric_values)
    maximum = max(numeric_values)

    variance = sum(
        (value - mean) ** 2
        for value in numeric_values
    ) / count

    standard_deviation = math.sqrt(variance)

    sorted_values = sorted(numeric_values)
    middle = count // 2

    if count % 2 == 0:
        median = (
            sorted_values[middle - 1]
            + sorted_values[middle]
        ) / 2
    else:
        median = sorted_values[middle]

    return {
        "count": count,
        "mean": mean,
        "min": minimum,
        "max": maximum,
        "std_dev": standard_deviation,
        "median": median
    }


def compute_categorical_stats(values):
    clean_values = [
        value for value in values
        if not is_missing(value)
    ]

    count = len(clean_values)

    if count == 0:
        return {
            "count": 0,
            "unique_count": 0,
            "mode": None,
            "mode_frequency": 0,
            "top_5": []
        }

    frequency_counts = Counter(clean_values)
    top_5 = frequency_counts.most_common(5)
    mode, mode_frequency = top_5[0]

    return {
        "count": count,
        "unique_count": len(frequency_counts),
        "mode": mode,
        "mode_frequency": mode_frequency,
        "top_5": top_5
    }


def main():
    with open(file_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        column_names = reader.fieldnames

    print("DATASET OVERALL SUMMARY")
    print("=" * 80)
    print("Total Row Count:", len(rows))
    print("Total Column Count:", len(column_names))

    column_types = {}
    missing_counts = {}

    for column in column_names:
        missing_counts[column] = sum(
            is_missing(row[column])
            for row in rows
        )

        column_types[column] = infer_column_type(rows, column)

    print("\nMISSING VALUES PER COLUMN")
    print("=" * 80)

    for column, count in missing_counts.items():
        print(f"{column}: {count}")

    print("\nINFERRED DATA TYPES")
    print("=" * 80)

    for column, inferred_type in column_types.items():
        print(f"{column}: {inferred_type}")

    print("\nNUMERIC COLUMN STATISTICS")
    print("=" * 80)

    for column in column_names:
        if column_types[column] == "numeric":
            values = [row[column] for row in rows]
            statistics = compute_numeric_stats(values)

            print(f"\nColumn: {column}")

            for key, value in statistics.items():
                print(f"{key}: {value}")

    print("\nCATEGORICAL COLUMN STATISTICS")
    print("=" * 80)

    for column in column_names:
        if column_types[column] == "categorical":
            values = [row[column] for row in rows]
            statistics = compute_categorical_stats(values)

            print(f"\nColumn: {column}")
            print("Count:", statistics["count"])
            print("Unique Values:", statistics["unique_count"])
            print("Mode:", statistics["mode"])
            print("Mode Frequency:", statistics["mode_frequency"])
            print("Top 5 Values:")

            for value, frequency in statistics["top_5"]:
                print(f"  {value}: {frequency}")

    print("\n" + "=" * 80)
    print("PURE PYTHON DESCRIPTIVE STATISTICS ANALYSIS COMPLETED")
    print("=" * 80)


if __name__ == "__main__":
    main()
