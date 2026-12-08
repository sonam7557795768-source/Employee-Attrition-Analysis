
import pandas as pd

# 1. Load raw dataset
df = pd.read_csv("data/raw_hr_data.csv")

print("Rows and Columns:", df.shape)

quality_log = []

# 2. Trim extra whitespace in text columns
text_cols = df.select_dtypes(include="object").columns
trimmed_rows = 0

for col in text_cols:
    non_null = df[col].dropna()
    changed = non_null[non_null != non_null.str.strip()].index

    if len(changed) > 0:
        df.loc[changed, col] = df.loc[changed, col].str.strip()
        trimmed_rows += len(changed)

quality_log.append({
    "issue": "Leading or trailing whitespace",
    "rule_applied": "Trimmed extra spaces from text columns.",
    "rows_affected": int(trimmed_rows)
})

# 3. Check and handle missing values
missing_cells = int(df.isnull().sum().sum())
missing_rows = int(df.isnull().any(axis=1).sum())
# Store original missing tenure count before filling missing values
if "YearsAtCompany" in df.columns:
    original_missing_tenure = int(df["YearsAtCompany"].isnull().sum())
else:
    original_missing_tenure = 0

if missing_cells > 0:

    for col in df.columns[df.isnull().any()]:

        cnt = int(df[col].isnull().sum())

        if pd.api.types.is_numeric_dtype(df[col]):

            med = df[col].median()

            if pd.isna(med):
                raise ValueError(
                    f"Column {col} contains only missing values."
                )

            df[col] = df[col].fillna(med)

            rule = f"Filled missing values using median ({med})."

        else:

            mode_values = df[col].mode(dropna=True)

            if mode_values.empty:
                raise ValueError(
                    f"Column {col} contains only missing values."
                )

            mode_val = mode_values.iloc[0]

            df[col] = df[col].fillna(mode_val)

            rule = f"Filled missing values using mode ({mode_val})."

        quality_log.append({
            "issue": f"Missing values in {col}",
            "rule_applied": rule,
            "rows_affected": cnt
        })

else:
    quality_log.append({
        "issue": "Missing values",
        "rule_applied": "No missing values found.",
        "rows_affected": 0
    })

# 4. Check duplicate employee IDs
if "EmployeeNumber" in df.columns:

    duplicate_ids = int(df["EmployeeNumber"].duplicated().sum())

    quality_log.append({
        "issue": "Duplicate employee IDs",
        "rule_applied": "Checked EmployeeNumber for duplicate IDs.",
        "rows_affected": duplicate_ids
    })

# 5. Check exact duplicate rows
dup_count = int(df.duplicated().sum())

quality_log.append({
    "issue": "Exact duplicate records",
    "rule_applied": "Detected duplicate rows without silently deleting them.",
    "rows_affected": dup_count
})

# 6. Validate Attrition values
df["Attrition"] = df["Attrition"].astype("string").str.strip()

invalid_attrition = ~df["Attrition"].isin(["Yes", "No"])

if invalid_attrition.any():

    print("Invalid Attrition values:")
    print(df.loc[invalid_attrition, "Attrition"].value_counts(dropna=False))

    raise ValueError("Invalid or missing Attrition values found.")

# 7. Create binary Attrition_Flag
df["Attrition_Flag"] = df["Attrition"].map({
    "Yes": 1,
    "No": 0
})

quality_log.append({
    "issue": "Numeric Attrition flag",
    "rule_applied": "Mapped Yes to 1 and No to 0.",
    "rows_affected": len(df)
})

# 8. Remove constant columns after verification
const_cols = [
    c for c in ["EmployeeCount", "Over18", "StandardHours"]
    if c in df.columns and df[c].nunique(dropna=False) == 1
]

if const_cols:

    df = df.drop(columns=const_cols)

quality_log.append({
    "issue": "Constant columns",
    "rule_applied": f"Removed verified constant columns: {const_cols}",
    "rows_affected": len(df) if const_cols else 0
})

# 9. Display final data quality results
print("\nFinal Rows and Columns:", df.shape)

print("Missing values:", int(df.isnull().sum().sum()))

print("Exact duplicate rows:", int(df.duplicated().sum()))

print("\nOverall Attrition Rate (%):",
      round(df["Attrition_Flag"].mean() * 100, 2))

# 10. Attrition Rate by Department
print("\nAttrition Rate by Department (%):")

department_rate = (
    df.groupby("Department")["Attrition_Flag"]
    .mean() * 100
).round(2)

print(department_rate)

# 13. Check missing tenure
print("\n--- MISSING TENURE CHECK ---")

if "YearsAtCompany" in df.columns:

    missing_tenure = original_missing_tenure
    quality_log.append({
    "issue": "Missing tenure",
    "rule_applied": "Checked original missing values in YearsAtCompany.",
    "rows_affected": int(missing_tenure)
})
    print("Missing tenure records:", missing_tenure)

    if missing_tenure > 0:
        print(df[df["YearsAtCompany"].isnull()])
    else:
        print("No missing tenure values found.")

# 14. Check salary outliers using IQR
print("\n--- SALARY OUTLIER CHECK ---")

if "MonthlyIncome" in df.columns:

    Q1 = df["MonthlyIncome"].quantile(0.25)
    Q3 = df["MonthlyIncome"].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df["MonthlyIncome"] < lower_limit) |
        (df["MonthlyIncome"] > upper_limit)
    ]

    print("Lower limit:", lower_limit)
    print("Upper limit:", upper_limit)
    print("Number of salary outliers:", len(outliers))
    quality_log.append({
    "issue": "Salary outliers",
    "rule_applied": "Identified outliers using the IQR method.",
    "rows_affected": int(len(outliers))
})

# 15. Check departments with only one employee
print("\n--- SINGLE EMPLOYEE DEPARTMENT CHECK ---")

department_count = df["Department"].value_counts()

single_employee_departments = department_count[
    department_count == 1
]
quality_log.append({
    "issue": "Single employee departments",
    "rule_applied": "Identified departments containing only one employee.",
    "rows_affected": int(len(single_employee_departments))
})

print("Departments with only one employee:")

if len(single_employee_departments) > 0:
    print(single_employee_departments)
else:
    print("No departments with only one employee found.")



# 11. Save cleaned dataset
df.to_csv("data/cleaned_hr_data.csv", index=False)

# 12. Save data quality report
log_df = pd.DataFrame(
    quality_log,
    columns=["issue", "rule_applied", "rows_affected"]
)

log_df.to_csv("data/data_quality_log.csv", index=False)

print("\nSaved successfully:")
print("1. data/cleaned_hr_data.csv")
print("2. data/data_quality_log.csv")

print("\nDATA QUALITY REPORT")
print(log_df.to_string(index=False))


