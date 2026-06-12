# Bluestock Mutual Fund Analytics Capstone

## Project Overview

This project is an end-to-end Mutual Fund Analytics solution built using Python, SQL, SQLite, and Power BI. The objective is to transform raw mutual fund industry datasets into actionable business insights through ETL pipelines, performance analytics, risk analytics, investor behavior analysis, and interactive dashboards.

## Objectives

* Build an automated ETL pipeline
* Clean and transform mutual fund datasets
* Create a centralized SQLite database
* Perform Exploratory Data Analysis (EDA)
* Calculate fund performance metrics
* Analyze investor behavior and SIP trends
* Develop advanced risk analytics
* Build an interactive Power BI dashboard

## Datasets Used

1. Fund Master
2. NAV History
3. AUM by Fund House
4. Monthly SIP Inflows
5. Category Inflows
6. Industry Folio Count
7. Scheme Performance
8. Investor Transactions
9. Portfolio Holdings
10. Benchmark Indices

## Technology Stack

* Python
* Pandas
* NumPy
* SQLite
* SQL
* Plotly
* Matplotlib
* Seaborn
* Power BI
* GitHub

## Project Structure

```text
bluestock_mf_capstone/
├── data/
│   ├── raw/
│   └── processed/
├── scripts/
├── sql/
├── dashboard/
├── reports/
├── notebooks/
├── README.md
└── requirements.txt
```

## ETL Pipeline

The ETL process consists of:

1. Data ingestion
2. Data cleaning
3. Data validation
4. Data transformation
5. SQLite loading
6. Analytics generation

Run:

```bash
python run_pipeline.py
```

## Performance Analytics

Implemented metrics:

* Daily Returns
* CAGR
* Sharpe Ratio
* Sortino Ratio
* Alpha
* Beta
* Maximum Drawdown
* Tracking Error
* Fund Scorecard

## Advanced Analytics

* Historical VaR (95%)
* Conditional VaR (CVaR)
* Rolling 90-Day Sharpe Ratio
* Investor Cohort Analysis
* SIP Continuity Analysis
* Fund Recommendation System
* HHI Portfolio Concentration

## Power BI Dashboard

### Page 1 – Industry Overview

* Total AUM
* SIP Inflows
* Folios
* Schemes
* AUM Trend
* AMC Comparison

### Page 2 – Fund Performance

* Return vs Risk Analysis
* Fund Scorecard
* Benchmark Comparison

### Page 3 – Investor Analytics

* Investor Demographics
* Geographic Analysis
* Transaction Trends

### Page 4 – SIP & Market Trends

* SIP Growth Analysis
* Category Inflows
* Market Trend Comparison

## Key Insights

* SIP participation increased significantly between 2022 and 2025.
* Industry folios nearly doubled during the analysis period.
* Equity-oriented funds attracted the highest inflows.
* Risk-adjusted performance varied substantially across schemes.
* Investor participation expanded across multiple demographic segments.

## Deliverables

* SQLite Database
* ETL Pipeline
* EDA Analysis
* Performance Analytics
* Advanced Analytics
* Power BI Dashboard
* Final Report
* Presentation

## Author

Mythili S

B.Tech Graduate | Data Analytics Enthusiast

GitHub Repository: https://github.com/saramythili/mutual-fund-analytics
