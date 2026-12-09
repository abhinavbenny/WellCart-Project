
import pandas as pd
import random
from pathlib import Path

# Project data folder
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

# Generate 1,000 raw records
random.seed(42)

medicines = [
    "Paracetamol",
    "Amoxicillin",
    "Metformin",
    "Cetirizine",
    "Atorvastatin"
]

records = []

for i in range(1000):
    medicine = random.choice(medicines)

    # Add duplicate names with inconsistent formatting
    if random.random() < 0.15:
        medicine = medicine.lower()

    # Add missing expiry dates and mixed formats
    expiry = random.choice([
        "2027-05-20",
        "20/06/2027",
        "15-08-2027",
        None
    ])

    records.append({
        "record_id": i + 1,
        "medicine_name": medicine,
        "quantity": random.randint(1, 100),
        "expiry_date": expiry,
        "order_date": random.choice([
            "2026-11-20",
            "21/11/2026",
            "22-11-2026"
        ])
    })

# Create raw DataFrame
df = pd.DataFrame(records)

# Save raw data
df.to_csv(DATA_DIR / "raw_medicines.csv", index=False)

print("Raw dataset created:", len(df), "records")

# Clean medicine names
df["medicine_name"] = (
    df["medicine_name"].str.strip().str.title()
)

# Convert dates into a consistent format
df["expiry_date"] = pd.to_datetime(
    df["expiry_date"],
    format="mixed",
    errors="coerce"
)

df["order_date"] = pd.to_datetime(
    df["order_date"],
    format="mixed",
    errors="coerce"
)

# Handle missing expiry dates
df["expiry_date"] = df["expiry_date"].fillna(pd.NaT)

# Engineer a new column
df["days_until_expiry"] = (
    df["expiry_date"] - pd.Timestamp.today()
).dt.days

# Remove duplicate records
df = df.drop_duplicates(
    subset=[
        "medicine_name",
        "quantity",
        "expiry_date",
        "order_date"
    ]
)

# Group medicines and calculate total quantity
medicine_summary = (
    df.groupby("medicine_name")["quantity"]
    .sum()
    .reset_index()
)

# Create medicine category DataFrame
medicine_categories = pd.DataFrame({
    "medicine_name": medicines,
    "category": [
        "Pain Relief",
        "Antibiotic",
        "Diabetes",
        "Allergy",
        "Cholesterol"
    ]
})

# Merge cleaned data with medicine categories
df = pd.merge(
    df,
    medicine_categories,
    on="medicine_name",
    how="left"
)

# Save cleaned data
df.to_csv(
    DATA_DIR / "cleaned_medicines.csv",
    index=False
)

medicine_summary.to_csv(
    DATA_DIR / "medicine_summary.csv",
    index=False
)

# Display results
print("\nMerged dataset:")
print(df[["medicine_name", "category"]].head())

print("\nCleaned dataset:", len(df), "records")

print("\nMedicine summary:")
print(medicine_summary)

print("\nData cleaning completed successfully!")
