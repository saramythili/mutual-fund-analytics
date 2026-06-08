import pandas as pd
import os

DATA_FOLDER = "data/raw"

csv_files = [f for f in os.listdir(DATA_FOLDER) if f.endswith(".csv")]

print(f"\nFound {len(csv_files)} CSV files")

for file in csv_files:
    filepath = os.path.join(DATA_FOLDER, file)

    print("\n" + "="*60)
    print(f"Processing: {file}")
    print("="*60)

    try:
        df = pd.read_csv(filepath)

        print("\nShape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())

    except Exception as e:
        print(f"Error reading {file}: {e}")