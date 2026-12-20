-- 1. Overall salary statistics
SELECT
    COUNT(*) AS Total_Employees,
    ROUND(AVG(Salary), 2) AS Average_Salary,
    MIN(Salary) AS Minimum_Salary,
    MAX(Salary) AS Maximum_Salary
FROM employees;

-- 2. Average salary by department
SELECT
    Department,
    ROUND(AVG(Salary), 2) AS Average_Salary
FROM employees
GROUP BY Department
ORDER BY Average_Salary DESC;

-- 3. Average salary by job designation
SELECT
    Job_Title,
    ROUND(AVG(Salary), 2) AS Average_Salary
FROM employees
GROUP BY Job_Title
ORDER BY Average_Salary DESC;

-- 4. Top 10 highest-paid employees
SELECT
    Employee_ID, Name, Department, Job_Title, Salary
FROM employees
ORDER BY Salary DESC
LIMIT 10;

-- 5. Employee count by job title
SELECT
    Job_Title,
    COUNT(*) AS Employee_Count
FROM employees
GROUP BY Job_Title
ORDER BY Employee_Count DESC;

-- 6. Salary by experience group
SELECT
    CASE
        WHEN Experience_Years < 5 THEN '0-4 Years'
        WHEN Experience_Years < 10 THEN '5-9 Years'
        WHEN Experience_Years < 20 THEN '10-19 Years'
        ELSE '20+ Years'
    END AS Experience_Group,
    COUNT(*) AS Employee_Count,
    ROUND(AVG(Salary), 2) AS Average_Salary
FROM employees
GROUP BY Experience_Group
ORDER BY MIN(Experience_Years);

-- 7. Average salary by education level
SELECT
    Education_Level,
    ROUND(AVG(Salary), 2) AS Average_Salary
FROM employees
GROUP BY Education_Level
ORDER BY Average_Salary DESC;
