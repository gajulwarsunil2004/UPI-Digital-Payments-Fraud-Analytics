
import pandas as pd
from pathlib import Path

# 1. Project paths
project_path = Path(__file__).resolve().parent.parent
file_path = project_path / "Dataset" / "raw" / "paysim_raw.csv"
output_folder = project_path / "Dataset" / "cleaned"

output_folder.mkdir(parents=True, exist_ok=True)

# 2. Initialize analysis variables
fraud_by_type = {}
fraud_by_step = {}
top_fraud_transactions = pd.DataFrame()

total_fraud = 0
total_fraud_amount = 0

# 3. Process complete dataset in chunks
for chunk in pd.read_csv(file_path, chunksize=100_000):

    # Select simulated fraudulent transactions
    fraud = chunk[chunk["isFraud"] == 1]

    total_fraud += len(fraud)
    total_fraud_amount += fraud["amount"].sum()

    # Fraud by transaction type
    type_counts = fraud["type"].value_counts()

    for transaction_type, count in type_counts.items():
        fraud_by_type[transaction_type] = (
            fraud_by_type.get(transaction_type, 0) + count
        )

    # Fraud by simulation time step
    step_counts = fraud["step"].value_counts()

    for step, count in step_counts.items():
        fraud_by_step[step] = (
            fraud_by_step.get(step, 0) + count
        )

    # Keep top 10 highest-value fraudulent transactions
    columns = [
        "step", "type", "amount",
        "nameOrig", "nameDest",
        "oldbalanceOrg", "newbalanceOrig",
        "oldbalanceDest", "newbalanceDest"
    ]

    top_fraud_transactions = pd.concat(
        [top_fraud_transactions, fraud[columns]]
    ).nlargest(10, "amount")

# 4. Create fraud-by-type report
fraud_type_report = pd.DataFrame(
    list(fraud_by_type.items()),
    columns=["transaction_type", "fraud_count"]
).sort_values("fraud_count", ascending=False)

# 5. Create fraud-by-step report
fraud_step_report = pd.DataFrame(
    list(fraud_by_step.items()),
    columns=["step", "fraud_count"]
).sort_values("step")

# 6. Display results
print("\n--- FRAUD INVESTIGATION REPORT ---")
print("Total fraudulent transactions:", total_fraud)
print("Total fraudulent transaction value:", round(total_fraud_amount, 2))

print("\n--- FRAUD BY TRANSACTION TYPE ---")
print(fraud_type_report)

print("\n--- TOP 10 FRAUDULENT TRANSACTIONS ---")
print(top_fraud_transactions)

# 7. Save reports
fraud_type_report.to_csv(
    output_folder / "fraud_by_type.csv",
    index=False
)

fraud_step_report.to_csv(
    output_folder / "fraud_by_step.csv",
    index=False
)

top_fraud_transactions.to_csv(
    output_folder / "top_10_fraud_transactions.csv",
    index=False
)

print("\nFraud analysis reports saved successfully!")
