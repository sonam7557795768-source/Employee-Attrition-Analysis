# Insights Summary: Employee Attrition Analysis

## 1. Project Overview

This project analyzes employee attrition using an HR dataset containing 1,470 employee records, including 237 employees who left the organization.

Python was used for data cleaning and analysis, Excel was used for validation, and Power BI was used for interactive visualization.

## 2. Key Performance Indicators (KPIs)

| Metric | Result |
|---|---:|
| Total Employees | 1,470 |
| Employees Who Left (Attrition Yes) | 237 |
| Employees Who Stayed (Attrition No) | 1,233 |
| Overall Attrition Rate | 16.12% |

## 3. Department-wise Attrition Analysis

| Department | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| Human Resources | 63 | 12 | 19.05% |
| Research & Development | 961 | 133 | 13.84% |
| Sales | 446 | 92 | 20.63% |

**Insight:**

- Sales has the highest attrition rate at 20.63%.
- Human Resources has an attrition rate of 19.05%.
- Research & Development has the lowest attrition rate at 13.84%.

This indicates that attrition is not equally distributed across departments.

## 4. Overtime-wise Attrition Analysis

| OverTime | Total Employees | Employees Left | Attrition Rate |
|---|---:|---:|---:|
| No | 1,054 | 110 | 10.44% |
| Yes | 416 | 127 | 30.53% |

**Insight:**

- Employees working overtime have a higher attrition rate (30.53%).
- Employees not working overtime have a lower attrition rate (10.44%).
- The observed attrition rate among overtime employees is considerably higher.

This suggests that overtime status is associated with employee attrition in the analyzed dataset. However, it does not establish that overtime directly causes employees to leave.

## 5. Data Quality Findings

| Data Quality Check | Result |
|---|---:|
| Original Records | 1,470 |
| Cleaned Records | 1,470 |
| Original Columns | 35 |
| Final Columns | 33 |
| Missing Values | 0 |
| Exact Duplicate Rows | 0 |
| Duplicate Employee IDs | 0 |
| Missing Tenure Records | 0 |
| Salary Outliers Identified | 114 |
| Single-Employee Departments | 0 |

Three constant columns (EmployeeCount, Over18, and StandardHours) were removed during cleaning, and a derived column named Attrition_Flag was added.

Salary outliers were identified using the IQR method. They were not deleted.

## 6. Key Findings

1. The overall employee attrition rate is 16.12%.
2. Sales has the highest department-wise attrition rate at 20.63%.
3. Employees working overtime show a higher attrition rate (30.53%) than employees not working overtime (10.44%).
4. The cleaned dataset contains 1,470 records with no missing values or exact duplicate rows.
5. A total of 114 salary outliers were identified using the IQR method.

## 7. Recommendations

- HR teams can investigate the reasons behind higher attrition in the Sales department.
- Organizations can review overtime policies and employee workload.
- Regular employee satisfaction surveys and retention reviews can help identify potential concerns.
- HR teams can monitor department-wise and overtime-wise attrition regularly.

## 8. Conclusion

The analysis shows that employee attrition varies across departments and overtime categories. Sales has the highest department-wise attrition rate, while employees working overtime show a considerably higher attrition rate than those who do not.

The combination of Python, Excel, and Power BI provides a structured approach to cleaning, validating, analyzing, and visualizing HR data. These findings can help HR teams identify areas that may require further investigation and support better employee retention planning.
