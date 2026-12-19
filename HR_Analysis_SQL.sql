CREATE DATABASE HR_Analytics;
USE HR_Analytics;
CREATE TABLE employees (
    EmployeeID INT PRIMARY KEY,
    Age INT,
    Gender VARCHAR(20),
    Department VARCHAR(100),
    JobRole VARCHAR(100),
    MonthlyIncome DECIMAL(10,2),
    YearsAtCompany INT,
    YearsInCurrentRole INT,
    YearsSinceLastPromotion INT,
    YearsWithCurrManager INT,
    OverTime VARCHAR(10),
    JobSatisfaction INT,
    WorkLifeBalance INT,
    BusinessTravel VARCHAR(50),
    Attrition VARCHAR(10)
);

USE HR_Analytics;

SELECT COUNT(*) FROM employees;

SELECT * FROM employees;

SELECT Department,COUNT(*) AS emp_count FROM employees
GROUP BY Department
ORDER BY emp_count DESC;


SELECT Department,COUNT(*) AS Total_Employees,SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),2) AS Attrition_Rate FROM employees
GROUP BY Department
ORDER BY Attrition_Rate DESC;

SELECT  COUNT(*) AS Total_Employees,
SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
SUM(CASE WHEN Attrition = 'No' THEN 1 ELSE 0 END) AS Active_Employees,
ROUND(
SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
2
) AS Overall_Attrition_Rate
FROM employees;

SELECT Gender,COUNT(*) AS Total_Emp,
SUM(CASE WHEN  Attrition="Yes" THEN 1 ELSE 0 END) AS attrition_count,
ROUND(SUM(CASE WHEN Attrition="Yes" THEN 1 ELSE 0 END)*100.00/COUNT(*),2) AS attrition_rate FROM employees
GROUP BY Gender
ORDER BY attrition_rate;

SELECT EmployeeID,Age, Department,JobRole,MonthlyIncome FROM employees
WHERE MonthlyIncome>7000;

SELECT EmployeeID,Department, JobRole, OverTime, MonthlyIncome, YearsAtCompany, Attrition FROM employees
WHERE OverTime = 'Yes'
AND Attrition = 'Yes';

SELECT  OverTime, COUNT(*) AS Total_Employees,
SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,
ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),2) AS Attrition_Rate
FROM employees
GROUP BY OverTime;

SELECT EmployeeID,Age,Department,JobRole,YearsAtCompany,MonthlyIncome, Attrition
FROM employees
WHERE YearsAtCompany > 5
AND Attrition = 'Yes'
ORDER BY YearsAtCompany DESC;

SELECT EmployeeID,Department,JobRole,MonthlyIncome,YearsAtCompany, Attrition
FROM employees
WHERE MonthlyIncome < (
     SELECT AVG(MonthlyIncome)
    FROM employees
)
AND Attrition = 'Yes'
ORDER BY MonthlyIncome ASC;

SELECT AVG(MonthlyIncome)
FROM employees;

SELECT Department,COUNT(*) AS Employees_Left FROM employees
WHERE Attrition = 'Yes'
GROUP BY Department
HAVING COUNT(*) > 5
ORDER BY Employees_Left DESC;

CREATE TABLE departments (
    DepartmentID INT PRIMARY KEY,
    DepartmentName VARCHAR(100)
);

INSERT INTO departments (DepartmentID, DepartmentName)
VALUES(1, 'Research & Development'),
(2, 'Sales'),
(3, 'IT'),
(4, 'Finance'),
(5, 'Human Resources');

ALTER TABLE employees
ADD COLUMN DepartmentID INT;

UPDATE employees
SET DepartmentID = CASE
    WHEN Department = 'Research & Development' THEN 1
    WHEN Department = 'Sales' THEN 2
    WHEN Department = 'IT' THEN 3
    WHEN Department = 'Finance' THEN 4
    WHEN Department = 'Human Resources' THEN 5
END;

SELECT e.EmployeeID,e.JobRole, e.MonthlyIncome, d.DepartmentName,e.Attrition
FROM employees e
INNER JOIN departments d
ON e.DepartmentID = d.DepartmentID;

SELECT  d.DepartmentName, COUNT(*) AS Total_Employees,
SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left
FROM employees e
INNER JOIN departments d
    ON e.DepartmentID = d.DepartmentID
GROUP BY d.DepartmentName
ORDER BY Employees_Left DESC;

SELECT EmployeeID, Department,JobRole,MonthlyIncome,
DENSE_RANK() OVER (
        ORDER BY MonthlyIncome DESC
    ) AS Salary_Rank
FROM employees
ORDER BY MonthlyIncome DESC
LIMIT 5;

SELECT EmployeeID,Department,JobRole,YearsAtCompany,YearsSinceLastPromotion,MonthlyIncome,Attrition
FROM employees
WHERE YearsSinceLastPromotion > 3
AND Attrition = 'Yes'
ORDER BY YearsSinceLastPromotion DESC;

WITH SalaryRanking AS (SELECT EmployeeID,
Department,JobRole,MonthlyIncome,DENSE_RANK() OVER (
PARTITION BY Department
ORDER BY MonthlyIncome DESC ) AS Salary_Rank
FROM employees
)
SELECT * FROM SalaryRanking
WHERE Salary_Rank <= 3
ORDER BY Department, Salary_Rank;

SELECT CASE
WHEN YearsAtCompany <= 1 THEN 'New Employees'
WHEN YearsAtCompany BETWEEN 2 AND 5 THEN 'Mid-Level Employees'
ELSE 'Experienced Employees'
END AS Experience_Category,
COUNT(*) AS Total_Employees,
SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left FROM employees
GROUP BY Experience_Category
ORDER BY Total_Employees DESC;

SELECT CASE
WHEN YearsAtCompany <= 1 THEN 'New Employees'
WHEN YearsAtCompany BETWEEN 2 AND 5 THEN 'Mid-Level Employees'
ELSE 'Experienced Employees'
END AS Experience_Category,
SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Left,

    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS Attrition_Rate

FROM employees
GROUP BY Experience_Category
ORDER BY Attrition_Rate DESC;


SELECT
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Age IS NULL THEN 1 ELSE 0 END) AS Missing_Age,
    SUM(CASE WHEN Gender IS NULL THEN 1 ELSE 0 END) AS Missing_Gender,
    SUM(CASE WHEN Department IS NULL THEN 1 ELSE 0 END) AS Missing_Department,
    SUM(CASE WHEN JobRole IS NULL THEN 1 ELSE 0 END) AS Missing_JobRole,
    SUM(CASE WHEN MonthlyIncome IS NULL THEN 1 ELSE 0 END) AS Missing_Income,
    SUM(CASE WHEN Attrition IS NULL THEN 1 ELSE 0 END) AS Missing_Attrition
FROM employees;

SELECT 'Gender' AS Column_Name, Gender AS Value, COUNT(*) AS Total
FROM employees
GROUP BY Gender
UNION ALL
SELECT 'Attrition', Attrition, COUNT(*)
FROM employees
GROUP BY Attrition
UNION ALL
SELECT 'OverTime', OverTime, COUNT(*)
FROM employees
GROUP BY OverTime
UNION ALL
SELECT 'BusinessTravel', BusinessTravel, COUNT(*)
FROM employees
GROUP BY BusinessTravel
ORDER BY Column_Name, Value;

SELECT EmployeeID,COUNT(*) AS ID_Count FROM employees
GROUP BY EmployeeID
HAVING COUNT(*) > 1;

SELECT  EmployeeID,Age,Gender, Department,JobRole,MonthlyIncome,COUNT(*) AS Duplicate_Count
FROM employees
GROUP BY EmployeeID,Age,Gender,Department,JobRole,MonthlyIncome
HAVING COUNT(*) > 1;

SELECT
    EmployeeID,
    Age,
    MonthlyIncome,
    JobSatisfaction,
    WorkLifeBalance
FROM employees
WHERE Age < 18 OR Age > 60
   OR MonthlyIncome <= 0
   OR JobSatisfaction NOT BETWEEN 1 AND 4
   OR WorkLifeBalance NOT BETWEEN 1 AND 4;