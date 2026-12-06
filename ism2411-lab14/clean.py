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

print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

# Exercise #6 - Describing

print(df.describe())
# Suspicious statistics:
# 1. The maximum quantity_sold is 9999, which is most likely a placeholder
#    instead of a real order quantity.
# 2. The maximum revenue is 59994, which is unusually high compared
#    to the median revenue of 145.49.

# This is a placeholder value and does not represent a real order.
df = df[df["quantity_sold"] != 9999]

# Print the updated shape
print("Shape after removing placeholder quantities:", df.shape)

#Exercise 7- Save

df.to_csv("data/clean_sales.csv", index=False)

df = pd.read_csv("data/clean_sales.csv")
print(df.info())

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.info())

#Assesment question #1 
#Filling missing values feels the most ambiguous due to the fact
#that the average might not represent the actual quantity sold.
#I would want to know why the information was missing before deciding what to replace it with.

#2. I feel like my comments explain my thought process behind each decision.
#They aren't too complicated and clearly show my reasoning.

#3. After running describe(), I wasnt expecting some of the data to be negative
# even though it should be expected from customer returns.
