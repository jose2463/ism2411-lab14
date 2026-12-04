# Exercise #1 - Inspect 

import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())
# 1. Region has 111 missing values out of 4800.
# 2. Customer ID has 362 missing values out of 4800.
# 3. Unit Price is stored as a string instead of a numeric data type. 

#Exercise #2 - Standardize Column Names

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())

# Exercise #3 - Handle missing values

print("Shape before:", df.shape)

# Fill missing numeric values with the column mean
# Using mean to replaces missing values with the average.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Drop rows missing essential identifiers
# Order ID and Order Date are necessary to identify and track each sale.
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)

print(df.isnull().sum())

# Exercise #4 - Fix types

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("Dates converted to NaT:", df["order_date"].isnull().sum())

df["unit_price"] = df["unit_price"].str.replace("$", "").str.replace(",", "").astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

# Exercise #5 - Check Duplicates

