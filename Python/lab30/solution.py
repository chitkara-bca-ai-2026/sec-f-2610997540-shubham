from pathlib import Path

import pandas as pd


def main():
    data_path = Path(__file__).resolve().parent / "campus_sales.csv"
    df = pd.read_csv(data_path)
    numeric_columns = ("Units_Sold", "Revenue")

    print("=" * 78)
    print("STATISTICAL DATA ANALYSIS")
    print("=" * 78)
    print("\n--- Dataset ---")
    print(df.to_string(index=False))

    print("\n--- Numerical Column Statistics ---")
    for column in numeric_columns:
        print(
            f"{column} -> Mean: {df[column].mean():.2f} | "
            f"Max: {df[column].max():g} | Min: {df[column].min():g}"
        )

    while True:
        selected = input("\nSelect column (Units_Sold / Revenue): ").strip()
        match = next(
            (column for column in numeric_columns if column.casefold() == selected.casefold()),
            None,
        )
        if match:
            break
        print("Please choose Units_Sold or Revenue.")

    values = df[match]
    print(f"\n--- Summary for '{match}' ---")
    print(f"Mean Value   : {values.mean():.2f}")
    print(f"Maximum Value: {values.max():g}")
    print(f"Minimum Value: {values.min():g}")

    print("\n--- Record with Highest Value ---")
    print(df.loc[values.idxmax()].to_string())
    print("\n--- Record with Lowest Value ---")
    print(df.loc[values.idxmin()].to_string())
    print("=" * 78)


if __name__ == "__main__":
    main()
