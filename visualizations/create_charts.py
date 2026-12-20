import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_employee_data.csv")

# Create output folder
os.makedirs("visualizations", exist_ok=True)

# Chart styling
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

# 1. Average Salary by Department
plt.figure()
dept_salary = df.groupby("Department")["Salary"].mean().sort_values(ascending=False)

sns.barplot(x=dept_salary.index, y=dept_salary.values)
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig("visualizations/department_salary.png")
plt.close()

# 2. Salary Distribution
plt.figure()
sns.histplot(df["Salary"], bins=20, kde=True)
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig("visualizations/salary_distribution.png")
plt.close()

# 3. Experience vs Salary
plt.figure()
sns.scatterplot(
    data=df,
    x="Experience_Years",
    y="Salary",
    hue="Job_Title",
    alpha=0.6
)
plt.title("Experience vs Salary")
plt.xlabel("Experience (Years)")
plt.ylabel("Salary")
plt.tight_layout()
plt.savefig("visualizations/experience_salary.png")
plt.close()

# 4. Average Salary by Job Title
plt.figure()
job_salary = df.groupby("Job_Title")["Salary"].mean().sort_values()

sns.barplot(x=job_salary.values, y=job_salary.index)
plt.title("Average Salary by Job Designation")
plt.xlabel("Average Salary")
plt.ylabel("Job Title")
plt.tight_layout()
plt.savefig("visualizations/designation_salary.png")
plt.close()

# Print insights
print("\n========== VISUALIZATION INSIGHTS ==========")

print("\nDepartment-wise Average Salary:")
print(dept_salary.round(2))

print("\nDesignation-wise Average Salary:")
print(job_salary.round(2))

print("\nAverage Experience:", round(df["Experience_Years"].mean(), 2))
print("Average Salary:", round(df["Salary"].mean(), 2))

print("\nAll 4 charts generated successfully!")
