# Data Dictionary: Employee Attrition Analysis

| table | column | type | description | example/rule |
|---|---|---|---|---|
| raw_hr_data / cleaned_hr_data | Age | Integer | Age of the employee in years | 18 to 60 (e.g., 41) |
| raw_hr_data / cleaned_hr_data | Attrition | String | Whether the employee left the company | "Yes" or "No" (237 "Yes" records) |
| raw_hr_data / cleaned_hr_data | BusinessTravel | String | Frequency of business travel | "Travel_Rarely", "Travel_Frequently", "Non-Travel" |
| raw_hr_data / cleaned_hr_data | DailyRate | Integer | Daily rate value recorded in the dataset | 102 to 1499 (e.g., 1102) |
| raw_hr_data / cleaned_hr_data | Department | String | Organizational department | "Sales", "Research & Development", "Human Resources" |
| raw_hr_data / cleaned_hr_data | DistanceFromHome | Integer | Distance between employee's home and workplace in dataset-specific units | 1 to 29 (e.g., 1) |
| raw_hr_data / cleaned_hr_data | Education | Integer | Education level (1 = Below College to 5 = Doctor) | 1 to 5 (e.g., 2) |
| raw_hr_data / cleaned_hr_data | EducationField | String | Field of academic study | "Life Sciences", "Medical", "Marketing", "Technical Degree", "Human Resources", "Other" |
| raw_hr_data | EmployeeCount | Integer | Constant count flag per record | Always 1; removed during cleaning |
| raw_hr_data / cleaned_hr_data | EmployeeNumber | Integer | Unique employee identifier | Unique positive integer (e.g., 1 to 2068) |
| raw_hr_data / cleaned_hr_data | EnvironmentSatisfaction | Integer | Work environment satisfaction rating (1 = Low to 4 = Very High) | 1 to 4 (e.g., 2) |
| raw_hr_data / cleaned_hr_data | Gender | String | Employee gender | "Female" or "Male" |
| raw_hr_data / cleaned_hr_data | HourlyRate | Integer | Hourly rate value recorded in the dataset | 30 to 100 (e.g., 94) |
| raw_hr_data / cleaned_hr_data | JobInvolvement | Integer | Job involvement rating (1 = Low to 4 = Very High) | 1 to 4 (e.g., 3) |
| raw_hr_data / cleaned_hr_data | JobLevel | Integer | Employee job seniority level | 1 to 5 (e.g., 2) |
| raw_hr_data / cleaned_hr_data | JobRole | String | Specific job title or role | "Sales Executive", "Research Scientist", "Laboratory Technician", etc. |
| raw_hr_data / cleaned_hr_data | JobSatisfaction | Integer | Job satisfaction rating (1 = Low to 4 = Very High) | 1 to 4 (e.g., 4) |
| raw_hr_data / cleaned_hr_data | MaritalStatus | String | Marital status of the employee | "Single", "Married", "Divorced" |
| raw_hr_data / cleaned_hr_data | MonthlyIncome | Integer | Employee's monthly income in the dataset's recorded currency units | 1009 to 19999 (e.g., 5993) |
| raw_hr_data / cleaned_hr_data | MonthlyRate | Integer | Employee's monthly rate value recorded in the dataset | 2094 to 26999 (e.g., 19479) |
| raw_hr_data / cleaned_hr_data | NumCompaniesWorked | Integer | Number of previous companies worked for | 0 to 9 (e.g., 8) |
| raw_hr_data | Over18 | String | Indicates whether the employee is over 18 years old | Always "Y"; removed during cleaning |
| raw_hr_data / cleaned_hr_data | OverTime | String | Whether the employee works overtime | "Yes" or "No" |
| raw_hr_data / cleaned_hr_data | PercentSalaryHike | Integer | Percentage salary increase in the previous year | 11 to 25 (e.g., 11) |
| raw_hr_data / cleaned_hr_data | PerformanceRating | Integer | Performance appraisal rating | 3 = Excellent, 4 = Outstanding |
| raw_hr_data / cleaned_hr_data | RelationshipSatisfaction | Integer | Workplace relationship satisfaction rating (1 = Low to 4 = Very High) | 1 to 4 (e.g., 1) |
| raw_hr_data | StandardHours | Integer | Standard working hours benchmark | Always 80; removed during cleaning |
| raw_hr_data / cleaned_hr_data | StockOptionLevel | Integer | Employee stock option level | 0 to 3 (e.g., 0) |
| raw_hr_data / cleaned_hr_data | TotalWorkingYears | Integer | Total career work experience in years | 0 to 40 (e.g., 8) |
| raw_hr_data / cleaned_hr_data | TrainingTimesLastYear | Integer | Number of training sessions completed last year | 0 to 6 (e.g., 0) |
| raw_hr_data / cleaned_hr_data | WorkLifeBalance | Integer | Work-life balance rating (1 = Bad to 4 = Best) | 1 to 4 (e.g., 1) |
| raw_hr_data / cleaned_hr_data | YearsAtCompany | Integer | Number of years spent at the current company | 0 to 40 (e.g., 6) |
| raw_hr_data / cleaned_hr_data | YearsInCurrentRole | Integer | Number of years spent in the current job role | 0 to 18 (e.g., 4) |
| raw_hr_data / cleaned_hr_data | YearsSinceLastPromotion | Integer | Number of years since the last promotion | 0 to 15 (e.g., 0) |
| raw_hr_data / cleaned_hr_data | YearsWithCurrManager | Integer | Number of years working under the current manager | 0 to 17 (e.g., 5) |
| cleaned_hr_data | Attrition_Flag | Integer | Derived binary flag created from Attrition | 1 if Attrition = "Yes", otherwise 0 |

## Dataset Transformation Summary

- Original dataset: 1,470 rows and 35 columns.
- Removed constant columns: EmployeeCount, Over18, StandardHours.
- Added derived column: Attrition_Flag.
- Final cleaned dataset: 1,470 rows and 33 columns.
- No employee records were removed during cleaning.

