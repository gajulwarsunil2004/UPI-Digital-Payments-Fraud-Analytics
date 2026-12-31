import pandas as pd
from pathlib import Path

# 1. Locate the project dataset
project_path = Path(__file__).resolve().parent.parent
file_path = project_path / "Dataset" / "raw" / "paysim_raw.csv"

# 2. Check whether the file exists
if not file_path.exists():
    raise FileNotFoundError(f"Dataset not found: {file_path}")

print("Dataset found successfully!")

# 3. Read a sample of 10,000 rows
df = pd.read_csv(file_path, nrows=10000)

# 4. Display basic information
print("\n--- FIRST 5 RECORDS ---")
print(df.head())

print("\n--- DATASET SHAPE (SAMPLE) ---")
print(df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 5. Check fraud distribution in the sample
print("\n--- FRAUD DISTRIBUTION (SAMPLE) ---")
print(df["isFraud"].value_counts())

print("\n--- BASIC STATISTICS ---")
print(df[["amount", "oldbalanceOrg", "newbalanceOrig",
          "oldbalanceDest", "newbalanceDest"]].describe())

print("\nDataset overview completed!")