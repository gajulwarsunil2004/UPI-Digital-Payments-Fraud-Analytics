
UPI Digital Payments & Fraud Risk Analytics

Author: Gajulwar Sunil

Project Overview

An end-to-end data analytics project focused on understanding digital payment transaction patterns and identifying fraud risks using SQL, Python, Excel, and Power BI.

This project uses the PaySim simulated mobile-money transaction dataset to analyze transaction behaviour, detect fraud patterns, and generate business insights.

«Note: This is a UPI-style analytics case study using simulated PaySim data, not actual Indian UPI transaction records.»

Business Objectives

- Analyze overall transaction volume and transaction value.
- Identify fraud-labelled transactions.
- Calculate fraud rates by transaction type.
- Investigate high-value suspicious transactions.
- Analyze sender balance changes.
- Present findings through visualizations and dashboards.

Dataset

Source: "PaySim Dataset – Kaggle" (https://www.kaggle.com/datasets/ealaxi/paysim1)

- Total transactions: 6,362,620
- Fraud-labelled transactions: 8,213
- Dataset columns: 11
- Transaction categories: CASH_IN, CASH_OUT, DEBIT, PAYMENT, TRANSFER

Tools & Technologies

Tool| Purpose
Excel| Data exploration and analysis
Power Query| Data preparation
PostgreSQL| SQL analysis
Python| Data cleaning, EDA and visualization
Pandas| Data manipulation
Matplotlib / Seaborn| Data visualization
Power BI| Interactive dashboard
GitHub| Project version control and portfolio

Project Structure

UPI-Digital-Payments-Fraud-Analytics/
│
├── Dataset/
│   ├── raw/
│   └── cleaned/
│
├── Excel/
│
├── SQL/
│   ├── 01_data_validation.sql
│   ├── 02_transaction_analysis.sql
│   ├── 03_fraud_analysis.sql
│   └── 04_advanced_sql.sql
│
├── Python/
│   ├── 01_data_overview.py
│   ├── 02_data_cleaning.py
│   ├── 03_exploratory_analysis.py
│   ├── 04_fraud_analysis.py
│   └── 05_visualizations.py
│
├── PowerBI/
│
├── Screenshots/
│   └── Python_Charts/
│
├── Documentation/
│   └── SQL_Analysis_Insights.md
│
└── README.md

Key SQL Findings

- Total transactions: 6,362,620.
- Fraud-labelled transactions: 8,213.
- Overall fraud rate: approximately 0.1291%.
- Fraud-labelled transactions occur in CASH_OUT and TRANSFER categories.
- TRANSFER has a higher fraud rate than CASH_OUT in this dataset.

Python Analysis

Python was used for:

- Dataset overview.
- Data quality checks.
- Exploratory data analysis.
- Fraud distribution analysis.
- Fraud-related visualizations.

Generated charts include:

1. Transaction type distribution.
2. Fraud versus genuine transaction comparison.
3. Fraud by transaction type.
4. Transaction amount distribution.

SQL Analysis

SQL concepts used:

- Filtering and aggregation.
- GROUP BY and ORDER BY.
- CASE statements.
- Common Table Expressions.
- Window functions.
- Fraud rate calculations.
- Balance-change analysis.

Detailed findings are available in "Documentation/SQL_Analysis_Insights.md".

Power BI Dashboard

The Power BI section will present interactive analysis of:

- Transaction overview.
- Fraud risk distribution.
- Transaction type patterns.
- High-risk transaction behaviour.

Business Recommendations

- Monitor transaction categories with higher fraud rates.
- Investigate unusual transaction amounts and balance changes.
- Prioritize high-value suspicious transactions for review.
- Evaluate fraud detection performance using appropriate classification metrics.

How to Reproduce

1. Download the PaySim dataset from Kaggle.
2. Place the CSV in "Dataset/raw/".
3. Set up PostgreSQL and import the dataset.
4. Run the SQL scripts in order.
5. Set up Python dependencies and run the analysis scripts.
6. Open the Excel and Power BI files to explore the analysis and dashboard.

Author

Gajulwar Sunil

Data Analytics Project | SQL | Python | Excel | Power BI

Disclaimer

This is an educational portfolio project based on simulated transaction data. It is not affiliated with any bank, payment provider, or official UPI platform.
