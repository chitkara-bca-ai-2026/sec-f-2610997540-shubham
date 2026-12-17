from pathlib import Path

import pandas as pd


def main():
    data_path = Path(__file__).resolve().parent.parent / "sales_data.csv"
    df = pd.read_csv(data_path)

    print("=" * 78)
    print("SALES DATA ANALYSIS")
    print("=" * 78)
    print("\n--- 1. All Sales Transactions ---")
    print(df.to_string(index=False))
    print("\nDataset Shape:", df.shape)
    print("\nFirst 5 Rows:")
    print(df.head().to_string(index=False))

    while True:
        try:
            min_amt = float(input("\nEnter minimum amount to filter: ").strip())
            break
        except ValueError:
            print("Please enter a valid number.")

    filtered = df[df["Amount"] >= min_amt]
    print(f"\n--- 2. Transactions with Amount >= {min_amt:.2f} ---")
    if filtered.empty:
        print("No matching transactions.")
    else:
        print(filtered.to_string(index=False))
    print("Total Matching Records:", len(filtered))

    city = input("\nEnter City name to filter: ").strip()
    city_filtered = df[
        (df["City"].str.casefold() == city.casefold()) & (df["Amount"] >= min_amt)
    ]
    print(f"\n--- 3. Transactions in '{city}' with Amount >= {min_amt:.2f} ---")
    if city_filtered.empty:
        print("No matching transactions.")
    else:
        print(city_filtered.to_string(index=False))
    print("Total Matching Records:", len(city_filtered))
    print("=" * 78)


if __name__ == "__main__":
    main()
