import pandas as pd

# Fund Master
fund_master = pd.read_csv("data/processed/01_fund_master.csv")

print("\n" + "="*60)
print("FUND MASTER ANALYSIS")
print("="*60)

print("\nRows and Columns:")
print(fund_master.shape)

print("\nColumn Names:")
print(fund_master.columns.tolist())

print("\nMissing Values:")
print(fund_master.isnull().sum())

print("\nDuplicate Rows:")
print(fund_master.duplicated().sum())

print("\nSummary Statistics:")
print(fund_master.describe(include="all"))