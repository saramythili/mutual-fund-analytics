import pandas as pd
import os

# Folder containing CSV files
DATA_FOLDER = "data/raw"

print("\n" + "=" * 70)
print("DAY 1 - DATA INGESTION")
print("=" * 70)

# Find all CSV files
csv_files = [f for f in os.listdir(DATA_FOLDER) if f.endswith(".csv")]

print(f"\nTotal CSV Files Found: {len(csv_files)}")

# Process each CSV file
for file in csv_files:

    file_path = os.path.join(DATA_FOLDER, file)

    print("\n" + "=" * 70)
    print(f"FILE: {file}")
    print("=" * 70)

    try:
        df = pd.read_csv(file_path)

        print("\nShape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:")
        print(df.duplicated().sum())

    except Exception as e:
        print(f"Error reading {file}: {e}")

# --------------------------------------------------
# FUND MASTER ANALYSIS
# --------------------------------------------------

print("\n" + "=" * 70)
print("FUND MASTER ANALYSIS")
print("=" * 70)

try:
    fund_master = pd.read_csv("data/raw/01_fund_master.csv")

    print("\nColumns:")
    print(fund_master.columns.tolist())

    print("\nUnique Fund Houses:")

    if "fund_house" in fund_master.columns:
        print(fund_master["fund_house"].nunique())

    print("\nUnique Categories:")

    if "category" in fund_master.columns:
        print(fund_master["category"].unique())

    print("\nUnique Sub Categories:")

    if "subcategory" in fund_master.columns:
        print(fund_master["subcategory"].unique())

    print("\nUnique Risk Grades:")

    if "risk_grade" in fund_master.columns:
        print(fund_master["risk_grade"].unique())

except Exception as e:
    print(f"Fund Master Analysis Error: {e}")

# --------------------------------------------------
# NAV HISTORY ANALYSIS
# --------------------------------------------------

print("\n" + "=" * 70)
print("NAV HISTORY ANALYSIS")
print("=" * 70)

try:
    nav_history = pd.read_csv("data/raw/02_nav_history.csv")

    print("\nColumns:")
    print(nav_history.columns.tolist())

except Exception as e:
    print(f"NAV History Analysis Error: {e}")

print("\n" + "=" * 70)
print("DATA INGESTION COMPLETE")
print("=" * 70)