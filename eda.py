import pandas as pd

fund_master = pd.read_csv("data/processed/01_fund_master.csv")

print("\n" + "="*60)
print("FUND MASTER INSIGHTS")
print("="*60)

print("\nTotal Schemes:")
print(len(fund_master))

print("\nTotal Fund Houses:")
print(fund_master["fund_house"].nunique())

print("\nTop 10 Fund Houses by Scheme Count:")
print(fund_master["fund_house"].value_counts().head(10))

print("\nCategory Distribution:")
print(fund_master["category"].value_counts())

print("\nRisk Category Distribution:")
print(fund_master["risk_category"].value_counts())

print("\nTop 10 Fund Managers:")
print(fund_master["fund_manager"].value_counts().head(10))

print("\nAverage Expense Ratio:")
print(fund_master["expense_ratio_pct"].mean())

print("\nAverage Minimum SIP Amount:")
print(fund_master["min_sip_amount"].mean())