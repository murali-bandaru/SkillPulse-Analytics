# Data Quality Assessment Report

## 1. Introduction

This report documents the data quality assessment performed on the datasets used in the SkillPulse project.

The assessment ensures that the datasets are suitable for further analysis and visualization.

## 2. Datasets Evaluated

Two datasets were evaluated:

**Dataset 1: Technology Skills Demand**
- File: `skills-demand-india.csv`
- Contains technology skills and their reported job demand.
- Includes active job counts and demand percentages.

**Dataset 2: Technology Salary Information**
- File: `tech-salaries-stated-india.csv`
- Contains salary information for different categories.
- Includes salary quartiles and reported salary counts.

## 3. Data Quality Checks

### 3.1 Missing Values

Both datasets were checked for missing values.

**Result:** No missing values were identified in the datasets during the assessment.

### 3.2 Duplicate Records

Duplicate records were checked to identify repeated rows.

**Result:** No duplicate records were identified.

### 3.3 Data Types

The data types of all columns were inspected to ensure that numerical, categorical, and date-related fields were represented appropriately.

### 3.4 Statistical Summary

Descriptive statistics were generated to understand the numerical columns, including job counts, demand percentages, and salary quartiles.

## 4. Data Preprocessing

The following activities were performed:

- Created working copies of the original datasets.
- Prepared cleaned datasets.
- Saved processed datasets separately.
- Reloaded the processed datasets for verification.

## 5. Processed Dataset Files

- `skills_cleaned.csv`
- `salary_cleaned.csv`

## 6. Conclusion

The initial data quality assessment did not identify missing values or duplicate records.

The datasets were prepared for exploratory data analysis, salary analysis, skill prioritization, and technology domain analysis.

---

**Project:** SkillPulse  
**Report Type:** Data Quality Assessment