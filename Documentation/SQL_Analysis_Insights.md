
UPI Digital Payments & Fraud Risk Analytics

SQL Analysis Insights

Author: Gajulwar Sunil
Project: UPI Digital Payments & Fraud Risk Analytics
Database: PostgreSQL
Dataset: PaySim – Simulated Mobile Money Transactions
Analysis Tool: SQL

---

1. Project Overview

This project analyzes digital payment transaction patterns and identifies potential fraud risks using SQL.

The objective is to understand transaction behaviour, measure fraud activity, identify high-risk transaction types, and examine suspicious balance changes.

Dataset note: The project uses PaySim, a simulated mobile-money transaction dataset. It is a UPI-style analytics case study, not actual Indian UPI transaction data.

Dataset source: "PaySim on Kaggle" (https://www.kaggle.com/datasets/ealaxi/paysim1)

---

2. Dataset Information

The dataset contains 6,362,620 transactions and 11 columns.

Column| Description
"step"| Simulation time step
"type"| Transaction category
"amount"| Transaction amount
"nameOrig"| Sender account identifier
"oldbalanceOrg"| Sender balance before transaction
"newbalanceOrig"| Sender balance after transaction
"nameDest"| Receiver account identifier
"oldbalanceDest"| Receiver balance before transaction
"newbalanceDest"| Receiver balance after transaction
"isFraud"| Fraud label: 1 = fraud, 0 = non-fraud
"isFlaggedFraud"| Simulator's separate fraud-flag indicator

The five transaction types are:

- CASH_IN
- CASH_OUT
- DEBIT
- PAYMENT
- TRANSFER

Important: "step" represents simulated time, not a calendar date. "isFraud" and "isFlaggedFraud" are different fields and should not be treated as interchangeable.

---

3. Dataset Validation

The following SQL queries were used to validate the imported dataset.

3.1 Total transaction count

SELECT COUNT(*) AS total_transactions
FROM transactions;

Result: 6,362,620 transactions.

3.2 Total fraud transactions

SELECT COUNT(*) AS fraud_transactions
FROM transactions
WHERE isFraud = 1;

Result: 8,213 fraud-labelled transactions.

3.3 Overall fraud percentage

SELECT
    COUNT(*) AS total_transactions,
    COUNT(*) FILTER (WHERE isFraud = 1) AS fraud_transactions,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE isFraud = 1)
        / NULLIF(COUNT(*), 0),
        4
    ) AS fraud_percentage
FROM transactions;

Result: Approximately 0.1291% of transactions are labelled as fraudulent.

---

4. Transaction Analysis

4.1 Transaction count and amount by type

SELECT
    type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount), 2) AS total_transaction_amount,
    ROUND(AVG(amount), 2) AS average_transaction_amount
FROM transactions
GROUP BY type
ORDER BY total_transactions DESC;

Purpose: Understand which transaction categories have the highest volume and transaction value.

4.2 Transaction ranking

SELECT
    type,
    COUNT(*) AS total_transactions,
    RANK() OVER (
        ORDER BY COUNT(*) DESC
    ) AS transaction_rank
FROM transactions
GROUP BY type;

Purpose: Rank transaction categories based on their transaction volume using a window function.

---

5. Fraud Risk Analysis

5.1 Fraud count and fraud rate by transaction type

SELECT
    type,
    COUNT(*) AS total_transactions,
    COUNT(*) FILTER (WHERE isFraud = 1) AS fraud_count,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE isFraud = 1)
        / NULLIF(COUNT(*), 0),
        4
    ) AS fraud_rate
FROM transactions
GROUP BY type
ORDER BY fraud_count DESC;

Key findings:

Transaction type| Total transactions| Fraud transactions| Fraud rate
CASH_OUT| 2,237,500| 4,116| 0.1840%
TRANSFER| 532,909| 4,097| 0.7688%
CASH_IN| 1,399,284| 0| 0.0000%
DEBIT| 41,432| 0| 0.0000%
PAYMENT| 2,151,495| 0| 0.0000%

Insight: All fraud-labelled transactions in this dataset occur in CASH_OUT and TRANSFER categories. TRANSFER has the higher fraud rate within its category, while CASH_OUT has the slightly higher fraud count.

These findings describe this simulated dataset and should not automatically be generalized to real payment systems.

5.2 Fraud amount categories

SELECT
    CASE
        WHEN amount < 1000 THEN 'Low Amount'
        WHEN amount < 10000 THEN 'Medium Amount'
        WHEN amount < 100000 THEN 'High Amount'
        ELSE 'Very High Amount'
    END AS amount_category,
    COUNT(*) AS transaction_count,
    COUNT(*) FILTER (WHERE isFraud = 1) AS fraud_count
FROM transactions
GROUP BY amount_category
ORDER BY transaction_count DESC;

Purpose: Categorize transaction amounts and compare transaction volume with fraud counts across amount ranges.

5.3 Fraud summary using a CTE

WITH fraud_summary AS (
    SELECT
        type,
        COUNT(*) AS total_transactions,
        COUNT(*) FILTER (WHERE isFraud = 1) AS fraud_count,
        SUM(amount) FILTER (WHERE isFraud = 1) AS fraud_amount
    FROM transactions
    GROUP BY type
)
SELECT
    type,
    total_transactions,
    fraud_count,
    ROUND(
        100.0 * fraud_count / NULLIF(total_transactions, 0),
        4
    ) AS fraud_percentage,
    ROUND(COALESCE(fraud_amount, 0), 2) AS fraud_amount
FROM fraud_summary
ORDER BY fraud_count DESC;

Purpose: Use a Common Table Expression (CTE) to calculate fraud metrics by transaction type.

5.4 Top 10 highest-value fraud transactions

SELECT
    step,
    type,
    nameOrig,
    nameDest,
    amount
FROM transactions
WHERE isFraud = 1
ORDER BY amount DESC
LIMIT 10;

Purpose: Identify the highest-value transactions carrying a fraud label for further investigation.

---

6. Fraud Flag Analysis

SELECT
    isFraud,
    isFlaggedFraud,
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY isFraud, isFlaggedFraud
ORDER BY isFraud, isFlaggedFraud;

Purpose: Compare the simulator's fraud labels with its separate flagged-fraud indicator.

Insight: A transaction labelled as fraud is not necessarily the same as a transaction flagged by the simulator. Both fields need to be analyzed independently.

---

7. Advanced Fraud Analysis – Balance Changes

The following query examines sender balance changes in fraud-labelled transactions.

SELECT
    type,
    COUNT(*) AS fraud_transactions,
    ROUND(AVG(amount), 2) AS avg_fraud_amount,
    ROUND(
        AVG(oldbalanceOrg - newbalanceOrig), 2
    ) AS avg_sender_balance_decrease,
    ROUND(
        AVG(amount - (oldbalanceOrg - newbalanceOrig)), 2
    ) AS avg_sender_balance_difference
FROM transactions
WHERE isFraud = 1
GROUP BY type
ORDER BY fraud_transactions DESC;

Observed results:

Transaction type| Fraud transactions| Average fraud amount| Average sender balance decrease| Average sender balance difference
CASH_OUT| 4,116| 1,455,102.59| 1,453,796.46| 1,306.13
TRANSFER| 4,097| 1,480,891.67| 1,460,769.62| 20,122.05

Insight: The average fraud transaction amount is higher for TRANSFER than CASH_OUT in this analysis. The balance difference also varies between the two categories.

These balance differences are analytical observations, not proof of fraud on their own.

---

8. SQL Concepts Demonstrated

The project demonstrates the following SQL concepts:

SQL concept| Application
SELECT| Retrieve transaction information
WHERE| Filter fraud-labelled transactions
GROUP BY| Summarize transactions by type
ORDER BY| Sort results by volume or fraud count
COUNT()| Count transactions
SUM()| Calculate transaction amounts
AVG()| Calculate average transaction values
ROUND()| Format numerical results
CASE| Create transaction amount categories
FILTER| Calculate conditional fraud counts
NULLIF()| Prevent division by zero
COALESCE()| Handle NULL values
CTE| Organize multi-step analysis
RANK()| Rank transaction categories
LIMIT| Retrieve top transactions

---

9. Overall Business Insights
10. The dataset contains 6.36 million simulated transactions.
11. There are 8,213 fraud-labelled transactions.
12. The overall fraud rate is approximately 0.1291%.
13. CASH_OUT and TRANSFER contain all fraud-labelled transactions in this dataset.
14. TRANSFER has a higher category-level fraud rate than CASH_OUT.
15. Fraud transaction amounts and sender balance changes can be examined to identify patterns for further investigation.
16. The fraud label and simulator flag should be evaluated separately.

Business Recommendations

- Give additional monitoring attention to high-risk transaction categories.
- Use transaction amount and balance-change patterns as investigation signals.
- Review high-value suspicious transactions.
- Evaluate fraud detection using precision, recall, and false-positive rates rather than accuracy alone.
- Validate insights on real transaction data before applying them to an operational payment system.

---

10. Conclusion

SQL analysis was performed on the PaySim simulated mobile-money dataset using PostgreSQL.

The project covered data validation, transaction analysis, fraud distribution, amount categorization, fraud flag comparison, CTEs, window functions, and balance-change analysis.

The results provide a foundation for further analysis using Python and visualization using Power BI.

---

11. Tools and Technologies

- PostgreSQL
- SQL
- Python
- Excel
- Power BI
- Visual Studio Code
- Git and GitHub

---

12. Project Author

Gajulwar Sunil

Project Title: UPI Digital Payments & Fraud Risk Analytics

Role: Data Analytics Project

Focus Areas: SQL Analysis | Fraud Risk Analytics | Data Analysis | Business Insights

---

13. Dataset Reference

- "PaySim Dataset – Kaggle" (https://www.kaggle.com/datasets/ealaxi/paysim1)
- "Original PaySim Project" (https://github.com/EdgarLopezPhD/PaySim)

Disclaimer: This project is an educational analytics case study using simulated PaySim data. It is not affiliated with any payment provider and does not use actual UPI customer transactions.
