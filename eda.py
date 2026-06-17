import pandas as pd

# Load Dataset
df = pd.read_csv("SampleSuperstore.csv")

# First 5 Records
print("First 5 Records:")
print(df.head())

# Dataset Information
print("\nDataset Info:")
print(df.info())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate Records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Descriptive Statistics
print("\nDescriptive Statistics:")
print(df.describe())

# Category-wise Sales
print("\nSales by Category:")
print(df.groupby("Category")["Sales"].sum())

# Region-wise Profit
print("\nProfit by Region:")
print(df.groupby("Region")["Profit"].sum())