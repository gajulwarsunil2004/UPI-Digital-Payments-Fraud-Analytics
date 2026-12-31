
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Project paths
project_path = Path(__file__).resolve().parent.parent
file_path = project_path / "Dataset" / "raw" / "paysim_raw.csv"

output_folder = project_path / "Screenshots" / "Python_Charts"
output_folder.mkdir(parents=True, exist_ok=True)

# 2. Initialize analysis variables
type_counts = {}
fraud_counts = {0: 0, 1: 0}
fraud_by_type = {}

fraud_amounts = []
genuine_amounts = []

# 3. Read complete dataset in chunks
for chunk in pd.read_csv(file_path, chunksize=100_000):

    # Transaction type counts
    for key, value in chunk["type"].value_counts().items():
        type_counts[key] = type_counts.get(key, 0) + value

    # Genuine vs fraud counts
    for key, value in chunk["isFraud"].value_counts().items():
        fraud_counts[key] = fraud_counts.get(key, 0) + value

    # Fraud by transaction type
    fraud = chunk[chunk["isFraud"] == 1]

    for key, value in fraud["type"].value_counts().items():
        fraud_by_type[key] = fraud_by_type.get(key, 0) + value

    # Sample amounts to keep memory usage manageable
    fraud_amounts.extend(fraud["amount"].tolist())

    genuine = chunk.loc[chunk["isFraud"] == 0, "amount"]

    if len(genuine) > 0:
        genuine_amounts.extend(
            genuine.sample(
                n=min(100, len(genuine)),
                random_state=42
            ).tolist()
        )

# 4. Chart 1: Transaction type distribution
plt.figure(figsize=(9, 5))
plt.bar(type_counts.keys(), type_counts.values())
plt.title("Transaction Type Distribution")
plt.xlabel("Transaction Type")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig(output_folder / "01_transaction_type_distribution.png")
plt.close()

# 5. Chart 2: Genuine vs Fraud transactions
plt.figure(figsize=(7, 5))
plt.bar(
    ["Genuine", "Fraud"],
    [fraud_counts.get(0, 0), fraud_counts.get(1, 0)]
)
plt.title("Genuine vs Fraud Transactions")
plt.xlabel("Transaction Category")
plt.ylabel("Number of Transactions")
plt.tight_layout()
plt.savefig(output_folder / "02_fraud_vs_genuine.png")
plt.close()

# 6. Chart 3: Fraud by transaction type
plt.figure(figsize=(9, 5))
plt.bar(fraud_by_type.keys(), fraud_by_type.values())
plt.title("Fraud Transactions by Type")
plt.xlabel("Transaction Type")
plt.ylabel("Fraud Count")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig(output_folder / "03_fraud_by_type.png")
plt.close()

# 7. Chart 4: Transaction amount distribution
plt.figure(figsize=(9, 5))
plt.hist(
    genuine_amounts,
    bins=50,
    alpha=0.6,
    label="Genuine sample"
)
plt.hist(
    fraud_amounts,
    bins=50,
    alpha=0.6,
    label="Fraud"
)
plt.title("Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig(output_folder / "04_transaction_amount_distribution.png")
plt.close()

# 8. Completion
print("\nAll visualizations generated successfully!")

print("\nSaved chart files:")
for file in sorted(output_folder.glob("*.png")):
    print(file.name)
