import pandas as pd
import sqlite3
import os

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_employee_data.csv")

# Create database folder
os.makedirs("database", exist_ok=True)

# Connect to SQLite database
connection = sqlite3.connect("database/employee_salary.db")

# Store dataset in a table
df.to_sql("employees", connection, if_exists="replace", index=False)

# Verify database
cursor = connection.cursor()
cursor.execute("SELECT COUNT(*) FROM employees")
total_records = cursor.fetchone()[0]

print("========== DATABASE CREATED ==========")
print("Database: database/employee_salary.db")
print("Table: employees")
print("Total employee records:", total_records)

print("\nTable Columns:")
cursor.execute("PRAGMA table_info(employees)")
for column in cursor.fetchall():
    print(column[1])

connection.close()

print("\nDatabase creation completed successfully!")
