# Employee Attrition Analysis

An end-to-end HR analytics project analyzing **1,470** employee records (**237** attrition cases) across departments, job roles, and overtime status using **Python (`pandas`)**, **Excel**, and **Power BI**.

## Project Structure
* `data/` — Raw dataset (`raw_hr_data.csv`), cleaned dataset (`cleaned_hr_data.csv`), and quality log (`data_quality_log.csv`)
* `docs/` — Project synopsis, Software Requirements Specification (`srs.md`), data dictionary (`data_dictionary.md`), and summary notes
* `excel/` — Excel validation and cross-checking files
* `powerbi/` — Interactive Power BI dashboard (`HR_Attrition_Dashboard.pbix`)
* `python/` — Data cleaning and analysis script (`attrition_analysis.py`)

## Workflow & Key Steps
1. **Problem & Synopsis:** Defined the attrition problem statement, scope, tools, deliverables, and 6-week plan.
2. **SRS (`docs/srs.md`):** Documented users, assumptions, constraints, functional/non-functional requirements, data requirements, and acceptance criteria.
3. **Data Dictionary (`docs/data_dictionary.md`):** Mapped tables, columns, data types, descriptions, and rules.
4. **Cleaning & Quality Log (`python/attrition_analysis.py`):** Cleaned data without silently dropping rows and logged fixes in `data/data_quality_log.csv`.
5. **Visualization (`powerbi/HR_Attrition_Dashboard.pbix`):** Built KPI cards and breakdowns by department, job role, and overtime.

## Key Findings
* Total Employees: 1,470
* Employees Who Left: 237
* Overall Attrition Rate: 16.12%
* Highest Department Attrition: Sales (20.63%)
* Attrition Rate with Overtime: 30.53%
* Attrition Rate without Overtime: 10.44%
* Salary Outliers Identified: 114 (not removed)

## How to Run
1. Clone the repository.
2. Install pandas:
   `pip install pandas`
3. Open the project folder in VS Code.
4. Run the Python script from the project root:
   `python python/attrition_analysis.py`

## Project Outputs
* Cleaned HR dataset: `data/cleaned_hr_data.csv`
* Data quality log: `data/data_quality_log.csv`
* Excel validation: `excel/`
* Power BI dashboard: `powerbi/HR_Attrition_Dashboard.pbix`