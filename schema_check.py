import pandas as pd

files = [
    "02_nav_history.csv",
    "08_investor_transactions.csv"
]

for file in files:

    print("\n" + "=" * 60)
    print(file)
    print("=" * 60)

    df = pd.read_csv(f"data/processed/{file}")

    print(df.columns.tolist())