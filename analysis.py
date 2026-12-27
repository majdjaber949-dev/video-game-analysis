import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv("data/vgsales.csv")

# Check data quality
rows_before = len(df)
missing_years = df["Year"].isna().sum()
missing_publishers = df["Publisher"].isna().sum()

print("\nDuplicate Rows:", df.duplicated().sum())

print("\nInconsistent Text Values:")
for col in ["Name", "Platform", "Genre", "Publisher"]:
    values = df[col].dropna()
    spaces = (values != values.str.strip()).sum()
    print(col, ":", spaces)

sales_columns = ["NA_Sales", "EU_Sales", "JP_Sales",
                 "Other_Sales", "Global_Sales"]

print("\nNegative Sales Values:")
print((df[sales_columns] < 0).sum().sum())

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
# Remove games without a known release year
df = df.dropna(subset=["Year"])

publishers_filled = df["Publisher"].isna().sum()

# Fill missing publisher names with Unknown
df["Publisher"] = df["Publisher"].fillna("Unknown")

# Check the data after cleaning
print("\nMissing values after cleaning:")
print(df.isna().sum())

print("\nNew dataset shape:")
print(df.shape)

# Show cleaning results
print("\nCleaning Summary:")
print("Rows before cleaning:", rows_before)
print("Missing Year values removed:", missing_years)
print("Original missing publishers:", missing_publishers)
print("Publishers actually filled:", publishers_filled)
print("Rows after cleaning:", len(df))

# Save cleaned dataset
df.to_csv("results/vgsales_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully.")



# Select rows and columns using loc
print("\nUsing loc:")
print(df.loc[0:4, ["Name", "Genre", "Global_Sales"]])

# Select rows and columns using iloc
print("\nUsing iloc:")
print(df.iloc[0:5, [1, 4, 10]])


# Filter games
filtered_games = df[(df["Genre"] == "Action") & (df["Global_Sales"] > 1)]

print("\nFiltered Games:")
print(filtered_games[["Name", "Platform", "Global_Sales"]].head())






# Add sales from other regions
df["Sales_Outside_NA"] = df["EU_Sales"] + df["JP_Sales"] + df["Other_Sales"]

print("\nSales Outside North America:")
print(df[["Name", "Sales_Outside_NA"]].head())



# Sort games by global sales
top_games = df.sort_values(by="Global_Sales", ascending=False)

print("\nTop 5 Games:")
print(top_games[["Name", "Platform", "Global_Sales"]].head(5))


# Group games by genre
genre_summary = df.groupby("Genre")["Global_Sales"].agg(["mean", "count"])

print("\nSales by Genre:")
print(genre_summary)


# Convert sales to NumPy array
sales = df["Global_Sales"].to_numpy()

# Calculate basic statistics
print("\nNumPy Results:")
print("Mean:", np.mean(sales))
print("Standard Deviation:", np.std(sales))
print("Maximum:", np.max(sales))

max_index = np.argmax(sales)
print("Index of maximum sales:", max_index)
print("Game:", df.iloc[max_index]["Name"])

# Label games based on sales
sales_labels = np.where(sales > 1, "High", "Low")
print("\nSales Labels:")
print(sales_labels[:5])

# Normalize sales values
df["Sales_Zscore"] = (sales - sales.mean()) / sales.std()

print("\nNormalized Sales:")
print(df["Sales_Zscore"].head())

# Pandas uses ddof=1, while NumPy uses ddof=0 by default
print("\nPandas Standard Deviation:", df["Global_Sales"].std())
print("NumPy Standard Deviation:", np.std(sales))



# Create a sales summary by genre
summary = df.groupby("Genre")["Global_Sales"].agg(["mean", "max"])

# Save the summary
summary.to_csv("results/summary.csv")

print("\nSales Summary:")
print(summary)




# Calculate Z-score for European sales
eu_sales = df["EU_Sales"].to_numpy()
df["EU_Sales_Zscore"] = (eu_sales - eu_sales.mean()) / eu_sales.std()

print("\nEuropean Sales Z-score:")
print(df["EU_Sales_Zscore"].head())