
import pandas as pd
from pathlib import Path

# 1. Locate dataset
project_path = Path(__file__).resolve().parent.parent
file_path = project_path / "Dataset" / "raw" / "paysim_raw.csv"
output_folder = project_path / "Dataset" / "cleaned"

output_folder.mkdir(parents=True, exist_ok=True)

# 2. Initialize totals
total_transactions = 0
total_amount = 0
fraud_count = 0
fraud_amount = 0

# Store summaries from each chunk
type_summaries = []

# 3. Process complete dataset in chunks
for chunk in pd.read_csv(file_path, chunksize=100_000):

    total_transactions += len(chunk)
    total_amount += chunk["amount"].sum()

    fraud_rows = chunk[chunk["isFraud"] == 1]

    fraud_count += len(fraud_rows)
    fraud_amount += fraud_rows["amount"].sum()

    # Transaction type and fraud summary
    summary = (
        chunk.groupby(["type", "isFraud"])
        .agg(
            transaction_count=("amount", "size"),
            total_amount=("amount", "sum")
        )
        .reset_index()
    )

    type_summaries.append(summary)

# 4. Combine all chunk summaries
type_analysis = pd.concat(type_summaries)

type_analysis = (
    type_analysis.groupby(["type", "isFraud"])
    [["transaction_count", "total_amount"]]
    .sum()
    .reset_index()
)

# 5. Calculate overall business KPIs
fraud_percentage = (
    fraud_count / total_transactions * 100
)

average_amount = total_amount / total_transactions

print("\n--- OVERALL BUSINESS ANALYSIS ---")
print("Total transactions:", total_transactions)
print("Total transaction value:", round(total_amount, 2))
print("Average transaction amount:", round(average_amount, 2))
print("Fraud transactions:", fraud_count)
print("Fraud transaction value:", round(fraud_amount, 2))
print("Fraud percentage:", round(fraud_percentage, 4), "%")

print("\n--- TRANSACTION TYPE AND FRAUD ANALYSIS ---")
print(type_analysis)

# 6. Save results
type_analysis.to_csv(
    output_folder / "python_fraud_by_type.csv",
    index=False
)

print("\nEDA analysis completed!")
print("Results saved successfully!")
