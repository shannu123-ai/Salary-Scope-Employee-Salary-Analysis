import sqlite3
import pandas as pd

connection = sqlite3.connect("database/employee_salary.db")

with open("database/queries.sql", "r", encoding="utf-8-sig") as file:
    sql_content = file.read()

queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

print("========== SQL QUERY RESULTS ==========")

for number, query in enumerate(queries, start=1):
    print(f"\nQUERY {number}")
    result = pd.read_sql_query(query, connection)
    print(result.to_string(index=False))

connection.close()

print("\nAll SQL queries executed successfully!")
