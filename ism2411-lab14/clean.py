# Exercise #1 - Inspect 

import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())
# 1. Region has 111 missing values out of 4800.
# 2. Customer ID has 362 missing values out of 4800.
# 3. Unit Price is stored as a string instead of a numeric data type. 

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())