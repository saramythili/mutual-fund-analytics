import sqlite3
import pandas as pd
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

print("Connecting to database...")

conn = sqlite3.connect("mutual_funds.db")

queries = {

    "top_5_funds_by_5yr_return": """
    SELECT
        scheme_name,
        return_5yr_pct
    FROM fact_performance
    ORDER BY return_5yr_pct DESC
    LIMIT 5;
    """,

    "top_10_funds_by_sharpe_ratio": """
    SELECT
        scheme_name,
        sharpe_ratio
    FROM fact_performance
    ORDER BY sharpe_ratio DESC
    LIMIT 10;
    """,

    "funds_with_expense_ratio_below_1": """
    SELECT
        scheme_name,
        expense_ratio_pct
    FROM fact_performance
    WHERE expense_ratio_pct < 1
    ORDER BY expense_ratio_pct;
    """,

    "average_nav": """
    SELECT
        ROUND(AVG(nav),2) AS average_nav
    FROM fact_nav;
    """,

    "monthly_average_nav": """
    SELECT
        substr(date,1,7) AS month,
        ROUND(AVG(nav),2) AS avg_nav
    FROM fact_nav
    GROUP BY month
    ORDER BY month;
    """,

    "transactions_by_state": """
    SELECT
        state,
        COUNT(*) AS total_transactions
    FROM fact_transactions
    GROUP BY state
    ORDER BY total_transactions DESC;
    """,

    "transactions_by_gender": """
    SELECT
        gender,
        COUNT(*) AS total_transactions
    FROM fact_transactions
    GROUP BY gender;
    """,

    "kyc_status_distribution": """
    SELECT
        kyc_status,
        COUNT(*) AS total
    FROM fact_transactions
    GROUP BY kyc_status;
    """,

    "transaction_type_distribution": """
    SELECT
        transaction_type,
        COUNT(*) AS total
    FROM fact_transactions
    GROUP BY transaction_type;
    """,

    "top_aum_fund_houses": """
    SELECT
        fund_house,
        MAX(aum_crore) AS highest_aum
    FROM fact_aum
    GROUP BY fund_house
    ORDER BY highest_aum DESC
    LIMIT 10;
    """
}

for name, query in queries.items():

    print(f"Running: {name}")

    df = pd.read_sql_query(query, conn)

    output_file = f"reports/{name}.csv"

    df.to_csv(output_file, index=False)

    print(f"Saved: {output_file}")

conn.close()

print("\nAll SQL reports generated successfully!")