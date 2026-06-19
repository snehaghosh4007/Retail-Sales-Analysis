import pandas as pd

df = pd.read_csv("retail_sales_dataset.csv")

# Data ka overview
print(df.head())

# Duplicate check
print("Duplicate rows:", df.duplicated().sum())

# Duplicates remove
df = df.drop_duplicates()

# Missing values check
print("Missing values:")
print(df.isnull().sum())

# Missing values remove
df = df.dropna()

# Date ko datetime me convert karna
df["Date"] = pd.to_datetime(df["Date"])

# Final information
print(df.info())

print("Basic Statistics:")
print(df.describe())


print("Most Sold Category:")
print(df["Product Category"].mode())
import matplotlib.pyplot as plt

# Monthly sales
monthly_sales = df.groupby(df["Date"].dt.month)["Total Amount"].sum()

print("Monthly Sales:")
print(monthly_sales)

# Line chart
monthly_sales.plot(kind="line")

plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.title("Monthly Sales Trend")

plt.show()
# Step 4: Customer Analysis

# Gender wise sales
gender_sales = df.groupby("Gender")["Total Amount"].sum()

print("Gender Sales:")
print(gender_sales)


# Product category sales
category_sales = df.groupby("Product Category")["Total Amount"].sum()

print("Category Sales:")
print(category_sales)


# Bar chart
category_sales.plot(kind="bar")

import matplotlib.pyplot as plt

plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.title("Sales by Product Category")

plt.show()
# Step 5: Correlation Heatmap

# Step 5: Correlation Heatmap

import seaborn as sns

correlation = df.corr(numeric_only=True)

print(correlation)

sns.heatmap(correlation, annot=True)

plt.title("Correlation Heatmap")

plt.show()