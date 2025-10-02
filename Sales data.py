
# project_pipeline.py
# Mini Data Engineering Pipeline with Pandas, Matplotlib & SQLite

import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

# =============================
# Step 1: Load Data
# =============================
df = pd.read_csv("train.csv")   # ensure train.csv is in same folder

print("----- First 5 Rows -----")
print(df.head())

print("\n----- Info -----")
print(df.info())

print("\n----- Summary Statistics -----")
print(df.describe())

# =============================
# Step 2: Data Cleaning
# =============================

df = df.dropna()          # drop missing values
df = df.drop_duplicates() # drop duplicates

print("\n----- Cleaned Data Shape -----")
print(df.shape)

# =============================
# Step 3: Data Analysis
# =============================

if "Category" in df.columns:
    print("\nValue counts of Category:")
    print(df["Category"].value_counts())

if "Category" in df.columns and "Value" in df.columns:
    print("\nMean of Value per Category:")
    print(df.groupby("Category")["Value"].mean())

# =============================
# Step 4: Visualization
# =============================

if "Category" in df.columns:
    df["Category"].value_counts().plot(kind="bar")
    plt.title("Category Frequency")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.savefig("category_frequency.png")
    plt.show()

if "Value" in df.columns:
    df["Value"].hist(bins=20)
    plt.title("Distribution of Value")
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.savefig("value_distribution.png")
    plt.show()

# =============================
# Step 5: Save to SQLite DB
# =============================

# connect to SQLite (creates file if not exists)
conn = sqlite3.connect("cleaned_data.db")

# save dataframe to DB (replace if already exists)
df.to_sql("cleaned_table", conn, if_exists="replace", index=False)

print("\n✅ Cleaned data saved to SQLite database: cleaned_data.db (table: cleaned_table)")

# test query
query_result = pd.read_sql("SELECT * FROM cleaned_table LIMIT 5;", conn)
print("\n----- Sample from SQLite DB -----")
print(query_result)

conn.close()