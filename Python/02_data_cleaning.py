import pandas as pd
from pathlib import Path

# Locate project and dataset
project_path = Path(__file__).resolve().parent.parent
file_path = project_path / "Dataset" / "raw" / "paysim_raw.csv"
output_folder = project_path / "Dataset" / "cleaned"

output_folder.mkdir(parents=True, exist_ok=True)

# Read the dataset in chunks
chunk_size = 100_000

total_rows = 0
missing_values = {}
fraud_counts = {0: 0, 1: 0}
transaction_types = {}
negative_amounts = 0
invalid_fraud_labels = 0

for chunk in pd.read_csv(file_path, chunksize=chunk_size):

    total_rows += len(chunk)

    # Count missing values
    for column, count in chunk.isnull().sum().items():
        missing_values[column] = (
            missing_values.get(column, 0) + count
        )

    # Count fraud labels
    counts = chunk["isFraud"].value_counts()

    for label, count in counts.items():
        fraud_counts[label] = (
            fraud_counts.get(label, 0) + count
        )

    # Count transaction types
    for transaction_type, count in chunk["type"].value_counts().items():
        transaction_types[transaction_type] = (
            transaction_types.get(transaction_type, 0) + count
        )

    # Check negative amounts
    negative_amounts += (chunk["amount"] < 0).sum()

    # Check unexpected fraud labels
    invalid_fraud_labels += (
        ~chunk["isFraud"].isin([0, 1])
    ).sum()

# Display results
print("\n--- FULL DATASET QUALITY REPORT ---")

print("Total records:", total_rows)

print("\nMissing values:")
print(pd.Series(missing_values))

print("\nFraud distribution:")
print(pd.Series(fraud_counts))

print("\nTransaction types:")
print(pd.Series(transaction_types))

print("\nNegative amount records:", negative_amounts)

print("Invalid fraud labels:", invalid_fraud_labels)

# Save quality report
report = pd.DataFrame({
    "check": [
        "Total records",
        "Negative amount records",
        "Invalid fraud labels"
    ],
    "result": [
        total_rows,
        negative_amounts,
        invalid_fraud_labels
    ]
})

report.to_csv(
    output_folder / "data_quality_report.csv",
    index=False
)

print("\nData quality report saved successfully!")