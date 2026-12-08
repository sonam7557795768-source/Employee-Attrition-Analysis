# Software Requirements Specification (SRS): Employee Attrition Analysis

## 1. Introduction

This Software Requirements Specification (SRS) defines the functional and non-functional requirements for the **Employee Attrition Analysis** project.

The project analyzes 1,470 employee records, including 237 attrition cases, using Python (pandas), Excel, and Power BI to identify employee turnover patterns across departments, job roles, and overtime status.

## 2. Overall Description

### Users

- **HR Analysts:** Inspect data quality, validate metrics, and explore attrition trends across employee groups.
- **Department & People Managers:** Review role-level and overtime-related attrition patterns to support retention planning.
- **Project Evaluators / Reviewers:** Verify methodology, data integrity, and dashboard outputs.

### Assumptions

- The HR dataset contains 1,470 employee records with 237 recorded attrition cases and fields such as `EmployeeNumber`, `Attrition`, `Attrition_Flag`, `Department`, `JobRole`, and `OverTime`.
- Cleaned outputs and validation checks accurately reflect the underlying employee records without silently dropping rows.
- Users viewing the Power BI report have Power BI Desktop or an exported report view available.

### Constraints

- The project must follow the required folder structure: `data`, `python`, `excel`, `powerbi`, and `docs`.
- The project will primarily use Python (pandas), Microsoft Excel, and Power BI Desktop.
- Any data-cleaning adjustments must be recorded in the data quality log rather than silently removing records.

## 3. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR1 | Load raw HR employee data in Python and apply explicit cleaning rules without silently dropping rows. | High |
| FR2 | Export a data quality log (`data/data_quality_log.csv`) recording `issue`, `rule_applied`, and `rows_affected`. | High |
| FR3 | Save the cleaned dataset in `data/cleaned_hr_data.csv` and cross-check key counts in Excel. | High |
| FR4 | Display summary KPIs in Power BI, including Total Employees (1,470) and Attrition Count (237). | High |
| FR5 | Provide visual breakdowns of employee attrition by Department, JobRole, and OverTime in Power BI. | High |
| FR6 | Maintain project documentation, including `synopsis.md`, `srs.md`, `data_dictionary.md`, and `README.md`, in the repository. | Medium |

## 4. Non-Functional Requirements

| ID | Requirement | How Measured |
|---|---|---|
| NFR1 | **Data & Metric Accuracy:** KPI totals and category counts must match across Python, Excel, and Power BI. | Compare total headcount (1,470) and attrition count (237) across Python output, Excel checks, and Power BI cards with zero discrepancy. |
| NFR2 | **Reproducibility:** Cleaning and analysis steps can be re-run consistently on the project dataset. | Run the Python script successfully and verify that `data/cleaned_hr_data.csv` and `data/data_quality_log.csv` are generated without errors. |
| NFR3 | **Usability & Readability:** Dashboard visuals and documentation must be clear and easy to understand. | Confirm that all chart labels, legends, and headings are legible and free of overlapping elements in `HR_Attrition_Dashboard.pbix`. |
| NFR4 | **Maintainability:** Files must be organized logically across project directories. | Verify that files reside in their designated folders (`data`, `python`, `excel`, `powerbi`, and `docs`) and are committed to GitHub. |

## 5. Data Requirements

- **Input Data:** Tabular HR employee dataset containing 1,470 records and 237 attrition cases, with fields such as `EmployeeNumber`, `Attrition`, `Attrition_Flag`, `Department`, `JobRole`, and `OverTime`.
- **Output Data:** Cleaned dataset stored in `data/cleaned_hr_data.csv` and quality audit log stored in `data/data_quality_log.csv`, containing the columns `issue`, `rule_applied`, and `rows_affected`.
- **Data Types:** Numeric/integer fields for counts and flags, and categorical/text fields for labels such as department, job role, and yes/no indicators.

## 6. Acceptance Criteria

- `srs.md` and `synopsis.md` are saved inside the `docs/` folder with all required sections.
- The Python cleaning script runs without errors, generates `data/cleaned_hr_data.csv`, and produces `data/data_quality_log.csv` with the required columns and correct row counts.
- Excel validation confirms 1,470 total employees and 237 attrition cases.
- `HR_Attrition_Dashboard.pbix` is saved in the `powerbi/` folder and displays the required KPIs and Department, JobRole, and OverTime visuals.
- Project files and documentation are organized properly in the repository and committed to GitHub.

