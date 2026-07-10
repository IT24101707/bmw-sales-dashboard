"""
BMW Sales Analysis Project v2
Step 1: Data Acquisition

Downloads a public BMW sales dataset (2019-2023) with country and sales-channel
detail from GitHub (Kaggle-derived).

NOTE: This is a publicly available PRACTICE dataset, not BMW's real internal
sales figures. See the README / BRD for details.
"""

import requests
import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/HamzaTH2000/BMW_SALES_REPORT/main/BMW_Sales_Data.csv"

def fetch_data():
    print("Downloading BMW sales dataset (v2 — country & channel detail)...")
    response = requests.get(DATA_URL)
    response.raise_for_status()

    with open("bmw_sales.csv", "wb") as f:
        f.write(response.content)

    df = pd.read_csv("bmw_sales.csv")
    print(f"Downloaded {len(df)} rows, {len(df.columns)} columns")
    print(f"Columns: {list(df.columns)}")
    print(f"Models: {df['Model'].nunique()}, Countries: {df['Country'].nunique()}, Channels: {df['Channel'].nunique()}")
    return df


if __name__ == "__main__":
    df = fetch_data()
    print(df.head())
