"""
BMW Sales Analysis Project v2
Step 2: Analysis
"""

import pandas as pd

df = pd.read_csv("bmw_sales.csv")
df["Revenue"] = df["Unit Price"] * df["Quantity Sold"]
df["Model_Short"] = df["Model"].str.replace("BMW ", "", regex=False)

print("=" * 55)
print("OVERVIEW")
print("=" * 55)
print(f"Total records: {len(df)}")
print(f"Years covered: {df['Year'].min()} - {df['Year'].max()}")
print(f"Models: {df['Model_Short'].nunique()}")
print(f"Countries: {df['Country'].nunique()}")
print(f"Channels: {df['Channel'].unique().tolist()}")
print(f"Total units sold: {df['Quantity Sold'].sum():,}")
print(f"Total revenue (Unit Price x Qty): ${df['Revenue'].sum():,.0f}")

print("\n" + "=" * 55)
print("TOP MODELS BY UNITS SOLD")
print("=" * 55)
print(df.groupby("Model_Short")["Quantity Sold"].sum().sort_values(ascending=False).head(10))

print("\n" + "=" * 55)
print("TOP COUNTRIES BY UNITS SOLD")
print("=" * 55)
print(df.groupby("Country")["Quantity Sold"].sum().sort_values(ascending=False).head(10))

print("\n" + "=" * 55)
print("SALES BY CHANNEL")
print("=" * 55)
print(df.groupby("Channel")["Quantity Sold"].sum().sort_values(ascending=False))

print("\n" + "=" * 55)
print("REVENUE BY YEAR")
print("=" * 55)
print(df.groupby("Year")["Revenue"].sum())

print("\nNote: 'Revenue' is a derived field (Unit Price x Quantity Sold) computed")
print("from the raw dataset — the source data does not include Cost or Profit")
print("fields, so no profit margin is reported (avoiding invented figures).")
