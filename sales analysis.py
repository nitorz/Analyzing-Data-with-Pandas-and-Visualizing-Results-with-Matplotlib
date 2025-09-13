# Sales Data Analysis with Pandas and Matplotlib

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------
# Task 1: Load and Explore Data
# ---------------------------
try:
    df = pd.read_csv("sales_large.csv", parse_dates=["OrderDate"])
    print("Dataset loaded successfully.\n")
except FileNotFoundError:
    print("Error: sales.csv not found. Place the file in the same folder as this script.")
    exit()

# Inspect first few rows
print("First five rows of the dataset:")
print(df.head(), "\n")

# Explore structure
print("Dataset Info:")
print(df.info(), "\n")

# Check for missing values
print("Missing values per column:")
print(df.isnull().sum(), "\n")

# Clean missing values if any
df = df.dropna()

# ---------------------------
# Task 2: Basic Data Analysis
# ---------------------------
print("Descriptive statistics:")
print(df.describe(), "\n")

# Group by Region and compute mean Sales
grouped = df.groupby("Region")["Sales"].mean()
print("Average Sales by Region:")
print(grouped, "\n")

# Group by Category and compute total Quantity
category_sales = df.groupby("Category")["Quantity"].sum()
print("Total Quantity Sold by Category:")
print(category_sales, "\n")

# ---------------------------
# Task 3: Data Visualization
# ---------------------------
sns.set_style("whitegrid")

# 1. Line chart (Sales over time)
plt.figure(figsize=(8, 5))
plt.plot(df["OrderDate"], df["Sales"], marker="o", label="Daily Sales")
plt.title("Line Chart - Sales Over Time")
plt.xlabel("Order Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.legend()
plt.show()

# 2. Bar chart (Average Sales per Region)
plt.figure(figsize=(8, 5))
sns.barplot(x="Region", y="Sales", data=df, ci=None)
plt.title("Bar Chart - Average Sales per Region")
plt.xlabel("Region")
plt.ylabel("Average Sales")
plt.show()

# 3. Histogram (Distribution of Sales)
plt.figure(figsize=(8, 5))
plt.hist(df["Sales"], bins=10, edgecolor="black")
plt.title("Histogram - Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter plot (Sales vs Quantity)
plt.figure(figsize=(8, 5))
sns.scatterplot(x="Quantity", y="Sales", hue="Category", data=df, palette="Set2", s=100)
plt.title("Scatter Plot - Sales vs Quantity by Category")
plt.xlabel("Quantity")
plt.ylabel("Sales")
plt.legend(title="Category")
plt.show()
