# Unit 5 - Q5.1

import pandas as pd
import numpy as np

data = {
    "Order_ID": range(1, 16),
    "Date": pd.date_range("2026-01-01", periods=15),
    "Region": ["North", "South", "East", "West", "North"] * 3,
    "Category": ["Mobile", "Laptop", "Mobile", "Tablet", "Laptop"] * 3,
    "Product": ["A", "B", "C", "D", "E"] * 3,
    "Units_Sold": [2, 3, np.nan, 4, 5, 2, 6, 3, 4, 2, 5, 3, 4, 2, 1],
    "Unit_Price": [100, 200, 150, np.nan, 300, 100, 200, 150, 250, 300, 100, 200, 150, 250, 300]
}

df = pd.DataFrame(data)

# Add 2 duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Data:")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Calculate total sales
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned Data:")
print(df)

# loc and iloc
print("\nUsing loc:")
print(df.loc[df["Region"] == "North"])

print("\nUsing iloc:")
print(df.iloc[0:5])

# Group by Region
print("\nRegion Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Group by Category
print("\nCategory Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Statistical description
print("\nStatistics:")
print(df.describe())

# Save cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nFile saved successfully")
