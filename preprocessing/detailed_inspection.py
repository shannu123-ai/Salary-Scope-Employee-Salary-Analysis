import pandas as pd

df = pd.read_csv("dataset/raw_employee_data.csv")

print("\n========== BASIC INFORMATION ==========")
print("Dataset Shape:", df.shape)
print("Total Employees:", len(df))
print("Total Columns:", len(df.columns))

print("\n========== COLUMN INFORMATION ==========")
print(df.info())

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\n========== DUPLICATE RECORDS ==========")
print("Duplicate Rows:", df.duplicated().sum())
print("Duplicate Employee IDs:", df["Employee_ID"].duplicated().sum())

print("\n========== CATEGORY DISTRIBUTION ==========")

for col in ["Gender", "Department", "Job_Title",
            "Education_Level", "Location"]:
    print(f"\n{col}:")
    print(df[col].value_counts(dropna=False))

print("\n========== NUMERICAL SUMMARY ==========")
print(df[["Age", "Experience_Years", "Salary"]].describe())

print("\n========== FIRST 10 EMPLOYEES ==========")
print(df.head(10).to_string(index=False))

print("\n========== INSPECTION COMPLETED ==========")
