# Data Quality Report

## Scope

This report records validation results previously assessed for the processed CSV exports. It is not a fresh validation run against the current repository files; rerun checks before a new release.

## Processed dataset checks
-----------------------------------------------------------------------------------------------
| File                                | Rows | Columns | Missing-value cells | Duplicate rows |
|-------------------------------------|-----:|--------:|--------------------:|---------------:|
| `skills_with_domains.csv`           | 76   | 10      | 0                   | 0              |
| `salary_cleaned.csv`                | 27   | 9       | 0                   | 0              |
| `domain_demand_analysis.csv`        | 10   | 5       | 0                   | 0              |
| `student_skill_recommendations.csv` | 5    | 10      | 0                   | 0              |
------------------------------------------------------------------------------------------------
The row counts sum to 118 across four separate files. This is not a count of distinct entities across the project.

## Missing values and duplicates

The recorded checks found zero missing-value cells and zero exact duplicate rows in each assessed processed file. This does not prove that the source data is error-free or that records across different files represent unique real-world job postings.

## Aggregation reconciliation
----------------------------------------------------------
| Check                                        | Value   |
|----------------------------------------------|--------:|
| Sum of `active_jobs` across 76 skills        | 326,559 |
| Sum of `total_active_jobs` across 10 domains | 326,559 |
| Difference                                   | 0       |
----------------------------------------------------------
The domain aggregation reconciled arithmetically with the skill-level data. These are summed skill-level counts or mentions, not unique job-posting totals; a posting can mention multiple skills.

## Priority classification validation

The intended demand-share thresholds are:
--------------------------------
| Priority | Rule              |
|----------|-------------------|
| High     | `>= 20%`          |
| Medium   | `>= 5%` & `< 20%` |
| Low      | `< 5%`            |
--------------------------------
An earlier export contained labels that did not consistently follow these rules. The classification logic was corrected. Do not reuse the old category counts. Regenerate the corrected skill export and refresh dependent domain/recommendation outputs before publishing a priority distribution.

## Assessment

The recorded processed-file checks showed no missing-value cells or exact duplicate rows and the domain totals matched the skill-level totals. For a final release, rerun validation against the exact files being committed and record the validation date. Verify source metadata and attribution requirements before redistributing source datasets.
