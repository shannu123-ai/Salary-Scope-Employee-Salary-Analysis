import pandas as pd
import numpy as np
import os

# Load raw dataset
df = pd.read_csv("dataset/raw_employee_data.csv")

print("========== DATA PREPROCESSING STARTED ==========")
print("Original Shape:", df.shape)

# 1. Remove duplicate records
df = df.drop_duplicates()
df = df.drop_duplicates(subset=["Employee_ID"], keep="first")

# 2. Standardize text columns
text_columns = [
    "Name", "Gender", "Department",
    "Job_Title", "Education_Level", "Location"
]

for col in text_columns:
    df[col] = df[col].apply(
        lambda x: x.strip().title() if isinstance(x, str) else x
    )

# 3. Handle missing values
df["Name"] = df["Name"].fillna("Unknown")

categorical_columns = [
    "Gender", "Department", "Job_Title",
    "Education_Level", "Location"
]

for col in categorical_columns:
    df[col] = df[col].fillna(df[col].mode()[0])

numerical_columns = ["Age", "Experience_Years", "Salary"]

for col in numerical_columns:
    df[col] = df[col].fillna(df[col].median())

# 4. Convert numerical columns
for col in numerical_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].median())

# 5. Detect outliers using IQR
for col in numerical_columns:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = (df[col] < lower) | (df[col] > upper)

    print(f"{col} outliers detected:", outliers.sum())

    df[f"{col}_Outlier"] = outliers

# 6. Encode categorical columns
encoded_df = pd.get_dummies(
    df,
    columns=categorical_columns,
    dtype=int
)

# 7. Save cleaned datasets
os.makedirs("dataset", exist_ok=True)

df.to_csv("dataset/cleaned_employee_data.csv", index=False)

encoded_df.to_csv(
    "dataset/encoded_employee_data.csv",
    index=False
)

# 8. Generate cleaning report
print("\n========== CLEANING SUMMARY ==========")
print("Final Shape:", df.shape)
print("Remaining Missing Values:", df.isnull().sum().sum())
print("Remaining Duplicates:", df.duplicated().sum())

print("\nCleaned Dataset Saved Successfully!")
print("File: dataset/cleaned_employee_data.csv")
print("Encoded File: dataset/encoded_employee_data.csv")

print("\n========== PREPROCESSING COMPLETED ==========")
