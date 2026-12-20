import pandas as pd

df = pd.read_csv("dataset/raw_employee_data.csv")

print("\n========== DATASET OVERVIEW ==========")
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe(include="all").T)

print("\n========== INSPECTION COMPLETED ==========")
