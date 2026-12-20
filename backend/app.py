
from flask import Flask, jsonify, render_template, send_from_directory
import sqlite3
import os

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

DATABASE = "database/employee_salary.db"
VISUALIZATION_FOLDER = os.path.abspath("visualizations")


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# DASHBOARD HOME
@app.route("/")
def home():
    return render_template("index.html")


# PYTHON GENERATED CHARTS
@app.route("/visualizations/<path:filename>")
def visualization(filename):
    return send_from_directory(VISUALIZATION_FOLDER, filename)


# OVERALL SALARY SUMMARY
@app.route("/api/summary")
def summary():
    connection = get_connection()

    result = connection.execute("""
        SELECT
            COUNT(*) AS total_employees,
            ROUND(AVG(Salary), 2) AS average_salary,
            MIN(Salary) AS minimum_salary,
            MAX(Salary) AS maximum_salary,
            ROUND(AVG(Experience_Years), 2) AS average_experience
        FROM employees
    """).fetchone()

    connection.close()
    return jsonify(dict(result))


# DEPARTMENT ANALYSIS
@app.route("/api/departments")
def departments():
    connection = get_connection()

    results = connection.execute("""
        SELECT
            Department,
            ROUND(AVG(Salary), 2) AS average_salary,
            COUNT(*) AS employee_count
        FROM employees
        GROUP BY Department
        ORDER BY average_salary DESC
    """).fetchall()

    connection.close()
    return jsonify([dict(row) for row in results])


# DESIGNATION ANALYSIS
@app.route("/api/designations")
def designations():
    connection = get_connection()

    results = connection.execute("""
        SELECT
            Job_Title,
            ROUND(AVG(Salary), 2) AS average_salary,
            COUNT(*) AS employee_count
        FROM employees
        GROUP BY Job_Title
        ORDER BY average_salary DESC
    """).fetchall()

    connection.close()
    return jsonify([dict(row) for row in results])


# EMPLOYEE RECORDS
@app.route("/api/employees")
def employees():
    connection = get_connection()

    results = connection.execute("""
        SELECT
            Employee_ID,
            Name,
            Age,
            Department,
            Job_Title,
            Experience_Years,
            Salary
        FROM employees
        ORDER BY Salary DESC
        LIMIT 100
    """).fetchall()

    connection.close()
    return jsonify([dict(row) for row in results])


if __name__ == "__main__":
    app.run(debug=True)
