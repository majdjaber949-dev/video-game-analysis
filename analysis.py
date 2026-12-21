import pandas as pd

# Load the dataset
df = pd.read_csv("data/vgsales.csv")

# Show the first 5 rows
print("First 5 rows:")
print(df.head())

# Show the number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Show column data types
print("\nData Types:")
print(df.dtypes)

# Show missing values
print("\nMissing Values:")
print(df.isna().sum())



# Clean missing values
df = df.dropna(subset=["Year"])
df["Publisher"] = df["Publisher"].fillna("Unknown")

# Check the data after cleaning
print("\nMissing values after cleaning:")
print(df.isna().sum())

print("\nNew dataset shape:")
print(df.shape)