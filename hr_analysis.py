import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folder to save charts
os.makedirs(
    r"F:\HR_Analytics_Project\04_Python\Charts",
    exist_ok=True
)

df = pd.read_csv(
    r"F:\HR_Analytics_Project\03_SQL\EmployeeData.csv"
)
print(df)

print(df.head())

print(df.tail())

print(df.shape)

# Get dataset information
df.info()

# Statistical summary of numerical columns
print(df.describe())

# Count employees in each department
print(df["Department"].value_counts())

# Filter employees who left the company
left_emp=df[df["Attrition"]=="Yes"]
print(left_emp)
print(len(left_emp))

# Filter employees using multiple conditions
#Find employees who work in the IT department, earn more than 7,000, and have left the company.
filtered_emp=df[(df["Department"]=="IT") & (df["MonthlyIncome"]>7000) & (df["Attrition"]=="Yes")]
print(filtered_emp)
print("Total employees:", len(filtered_emp))

#How many employees are working in each department, and what is their average monthly income?
#Department-wise employee analysis
department_analysis=df.groupby("Department").agg(
Total_Emp=("EmployeeID","count"),
Avg_Income=("MonthlyIncome","mean")
)
print(department_analysis)
department_analysis.to_csv(
    r"F:\HR_Analytics_Project\04_Python\department_analysis.csv"
)

# Department-wise attrition analysis

department_attrition = df.groupby("Department").agg(
    Total_Employees=("EmployeeID", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

department_attrition["Attrition_Rate"] = (
    department_attrition["Employees_Left"] /
    department_attrition["Total_Employees"]
) * 100

print(department_attrition.round(2))

# Save department attrition results

department_attrition.to_csv(
    r"F:\HR_Analytics_Project\04_Python\department_attrition.csv"
)

# Sort employees by MonthlyIncome from highest to lowest
highest_paid=df.sort_values(by="MonthlyIncome",ascending=False)

# Display the top 10 highest-paid employees
print(highest_paid[["EmployeeID", "Department", "JobRole", "MonthlyIncome"]].head(10))

# Select specific columns
employee_details = df[[
    "EmployeeID",
    "Department",
    "MonthlyIncome",
    "Attrition"
]]

print(employee_details.head(10))

IT_emp=df.loc[df["Department"]=="IT",["EmployeeID","Department","JobRole","MonthlyIncome","Attrition"]]
print(IT_emp.head(10))

# Display the first 5 rows and first 4 columns
print(df.iloc[0:5, 0:4])

# Analyse overtime and attrition

overtime_analysis=df.groupby("OverTime").agg(
Total_Emp=("EmployeeID","count"),
Employees_Left=("Attrition",lambda x:(x=="Yes").sum())
)
overtime_analysis["Attrition_Rate"] = (
    overtime_analysis["Employees_Left"] /
    overtime_analysis["Total_Emp"]
) * 100

print(overtime_analysis.round(2))
# Save overtime analysis

overtime_analysis.to_csv(
    r"F:\HR_Analytics_Project\04_Python\overtime_analysis.csv"
)

# Business Travel and Attrition Analysis

travel_analysis = df.groupby("BusinessTravel").agg(
    Total_Employees=("EmployeeID", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

travel_analysis["Attrition_Rate"] = (
    travel_analysis["Employees_Left"] /
    travel_analysis["Total_Employees"]
) * 100

print(travel_analysis.round(2))
travel_analysis.to_csv(
    r"F:\HR_Analytics_Project\04_Python\business_travel_analysis.csv"
)



# Create employee tenure groups

df["Tenure_Group"] = pd.cut(
    df["YearsAtCompany"],
    bins=[-1, 1, 5, 10, 30],
    labels=["0-1 Years", "2-5 Years", "6-10 Years", "Above 10 Years"]
)

# Count employees in each tenure group

print("Employee Count by Tenure Group:")
print(df["Tenure_Group"].value_counts())

# Analyse attrition by tenure group

tenure_analysis = df.groupby("Tenure_Group", observed=True).agg(
    Total_Employees=("EmployeeID", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

# Calculate attrition rate

tenure_analysis["Attrition_Rate"] = (
    tenure_analysis["Employees_Left"] /
    tenure_analysis["Total_Employees"]
) * 100

# Display final result

print("\nAttrition Analysis by Tenure Group:")
print(tenure_analysis.round(2))

tenure_analysis.to_csv(
    r"F:\HR_Analytics_Project\04_Python\tenure_analysis.csv"
)

# Visualize attrition rate by tenure group

sns.barplot(
    x=tenure_analysis.index,
    y=tenure_analysis["Attrition_Rate"]
)

plt.title("Attrition Rate by Employee Tenure")
plt.xlabel("Years at Company")
plt.ylabel("Attrition Rate (%)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(
    r"F:\HR_Analytics_Project\04_Python\Charts\tenure_attrition.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Visualize attrition rate by overtime
sns.barplot(
x=overtime_analysis.index,
y=overtime_analysis["Attrition_Rate"]
)

plt.title("Attrition Rate by Overtime Status")
plt.xlabel("Overtime")
plt.ylabel("Attrition Rate(%)")
plt.tight_layout()
plt.savefig(
    r"F:\HR_Analytics_Project\04_Python\Charts\overtime_attrition.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Visualize business travel and attrition
sns.barplot(
x=travel_analysis.index,
y=travel_analysis["Attrition_Rate"]
)

plt.title("Attrition Rate by Business Travel Frequency")
plt.xlabel("Business Travel")
plt.ylabel("Attrition Rate(%)")
plt.gcf().set_facecolor("lightyellow")
plt.gca().set_facecolor("lightblue")
plt.tight_layout()
plt.savefig(
    r"F:\HR_Analytics_Project\04_Python\Charts\business_travel_attrition.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Visualize employee age distribution

sns.histplot(
df["Age"],
bins=10,
kde=True,
color="lightgreen"
)

plt.title("Employee Age Distribution")
plt.xlabel("Age")
plt.ylabel("No Of Employees")
plt.tight_layout()
plt.savefig(
    r"F:\HR_Analytics_Project\04_Python\Charts\age_distribution.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Visualize monthly income distribution
sns.histplot(
df["MonthlyIncome"],
bins=10,
kde=True,
)

plt.title("Monthly Income Distribution")
plt.xlabel("Monthly Income")
plt.ylabel("No Of Employees")
plt.tight_layout()
plt.savefig(
    r"F:\HR_Analytics_Project\04_Python\Charts\salary_distribution.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Visualize department-wise employee count
sns.countplot(
x=df["Department"]

)
plt.title("Employee Count by Department")
plt.xlabel("Department")
plt.ylabel("No Of Employees")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(
    r"F:\HR_Analytics_Project\04_Python\Charts\department_count.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

# Visualize gender-wise employee distribution

sns.countplot(
    data=df,
    x="Gender"
)

plt.title("Gender-wise Employee Distribution")
plt.xlabel("Gender")
plt.ylabel("Number of Employees")
plt.savefig(
    r"F:\HR_Analytics_Project\04_Python\Charts\gender_distribution.png",
    dpi=300,
    bbox_inches="tight"
)
plt.tight_layout()
plt.show()

# Analyse attrition by job satisfaction

satisfaction_analysis = df.groupby("JobSatisfaction").agg(
    Total_Employees=("EmployeeID", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

satisfaction_analysis["Attrition_Rate"] = (
    satisfaction_analysis["Employees_Left"] /
    satisfaction_analysis["Total_Employees"]
) * 100

print(satisfaction_analysis.round(2))

satisfaction_analysis.to_csv(
    r"F:\HR_Analytics_Project\04_Python\job_satisfaction_analysis.csv"
)

# Visualize attrition rate by job satisfaction

sns.barplot(
    x=satisfaction_analysis.index,
    y=satisfaction_analysis["Attrition_Rate"]
)

plt.title("Attrition Rate by Job Satisfaction")
plt.xlabel("Job Satisfaction Level")
plt.ylabel("Attrition Rate (%)")
plt.savefig(
    r"F:\HR_Analytics_Project\04_Python\Charts\job_satisfaction.png",
    dpi=300,
    bbox_inches="tight"
)
plt.tight_layout()
plt.show()

# Analyse attrition by work-life balance

worklife_analysis = df.groupby("WorkLifeBalance").agg(
    Total_Employees=("EmployeeID", "count"),
    Employees_Left=("Attrition", lambda x: (x == "Yes").sum())
)

worklife_analysis["Attrition_Rate"] = (
    worklife_analysis["Employees_Left"] /
    worklife_analysis["Total_Employees"]
) * 100

print(worklife_analysis.round(2))

worklife_analysis.to_csv(
    r"F:\HR_Analytics_Project\04_Python\worklife_balance_analysis.csv"
)

# Visualize attrition rate by work-life balance

sns.barplot(
    x=worklife_analysis.index,
    y=worklife_analysis["Attrition_Rate"]
)

plt.title("Attrition Rate by Work-Life Balance")
plt.xlabel("Work-Life Balance Level")
plt.ylabel("Attrition Rate (%)")
plt.savefig(
    r"F:\HR_Analytics_Project\04_Python\Charts\worklife_balance.png",
    dpi=300,
    bbox_inches="tight"
)
plt.tight_layout()
plt.show()