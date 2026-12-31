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


SELECT
    isFraud,
    isFlaggedFraud,
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY isFraud, isFlaggedFraud
ORDER BY isFraud, isFlaggedFraud;


SELECT
    type,
    COUNT(*) AS total_transactions,
    RANK() OVER (
        ORDER BY COUNT(*) DESC
    ) AS transaction_rank
FROM transactions
GROUP BY type;


-- 7. Fraud trend by simulation step

SELECT
    step,
    COUNT(*) AS total_transactions,
    COUNT(*) FILTER (WHERE isFraud = 1) AS fraud_count,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE isFraud = 1)
        / NULLIF(COUNT(*), 0),
        4
    ) AS fraud_rate
FROM transactions
GROUP BY step
HAVING COUNT(*) FILTER (WHERE isFraud = 1) > 0
ORDER BY fraud_count DESC
LIMIT 20;

-- 8. Investigate fraudulent transaction balance changes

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

-- 9. Identify sender accounts with repeated fraud transactions

SELECT
    nameOrig,
    COUNT(*) AS fraud_transaction_count,
    ROUND(SUM(amount), 2) AS total_fraud_amount,
    ROUND(AVG(amount), 2) AS average_fraud_amount
FROM transactions
WHERE isFraud = 1
GROUP BY nameOrig
HAVING COUNT(*) > 1
ORDER BY fraud_transaction_count DESC,
         total_fraud_amount DESC
LIMIT 20;


-- 10. Create reusable fraud summary view

CREATE OR REPLACE VIEW fraud_type_summary AS
SELECT
    type,
    COUNT(*) AS total_transactions,
    COUNT(*) FILTER (WHERE isfraud = 1) AS fraud_transactions,
    COUNT(*) FILTER (WHERE isfraud = 0) AS genuine_transactions,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE isfraud = 1)
        / NULLIF(COUNT(*), 0),
        4
    ) AS fraud_rate_percentage,
    ROUND(
        COALESCE(SUM(amount) FILTER (WHERE isfraud = 1), 0),
        2
    ) AS total_fraud_amount
FROM transactions
GROUP BY type;