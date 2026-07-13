
import pandas as pd

FILE_PATH = "fb_ads_president_scored_anon.csv"


def main():
    df = pd.read_csv(FILE_PATH)

    print("PANDAS DESCRIPTIVE STATISTICS ANALYSIS")
    print("=" * 80)

    print("\nDATASET STRUCTURE")
    print("Shape:", df.shape)

    print("\nCOLUMN DATA TYPES")
    print(df.dtypes)

    print("\nDATASET INFORMATION")
    df.info()

    print("\nNUMERIC SUMMARY STATISTICS")
    print("=" * 80)
    print(df.describe())

    print("\nNON-NUMERIC SUMMARY STATISTICS")
    print("=" * 80)
    print(df.describe(include=["object"]))

    missing_summary = pd.DataFrame({
        "Missing Count": df.isnull().sum(),
        "Missing Percentage": (df.isnull().sum() / len(df)) * 100
    })

    print("\nMISSING VALUE SUMMARY")
    print("=" * 80)
    print(missing_summary)

    categorical_columns = df.select_dtypes(exclude="number").columns

    print("\nCATEGORICAL COLUMN ANALYSIS")
    print("=" * 80)

    for column in categorical_columns:
        print(f"\nColumn: {column}")
        print("-" * 40)

        print("Unique Values:", df[column].nunique(dropna=True))

        print("Top 5 Values:")
        print(
            df[column]
            .value_counts(dropna=True)
            .head(5)
        )

    print("\n" + "=" * 80)
    print("PANDAS DESCRIPTIVE STATISTICS ANALYSIS COMPLETED")
    print("=" * 80)


if __name__ == "__main__":
    main()
