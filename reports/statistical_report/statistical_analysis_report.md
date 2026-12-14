# Statistical Analysis Report

## Dataset scope
-------------------------------------------------------
| Dataset      | Snapshot date   | Observation window |
|--------------|-----------------|--------------------|
| Skill demand | 1 December 2026 | 30 days            |
| Salary       | 1 December 2026 | 90 days            |
-------------------------------------------------------
The metadata records Jobspiq (`https://jobspiq.in/data`) and CC BY 4.0 attribution metadata. Verify current licence terms and attribution wording before redistribution.

## Skill-demand statistics

The dataset contains **76 skill records** mapped to **10 primary technology domains**.
---------------------------------------------------------
| Measure                              | Result         |
|--------------------------------------|---------------:|
| Mean active-job count per skill      | 4,296.8        |
| Median active-job count per skill    | 2,612          |
| Mean reported demand share           | 5.62%          |
| Median reported demand share         | 3.4%           |
| Highest demand share                 | 31.3% — Python |
| Lowest demand share                  | 0.4% — Swift   |
| Sum of skill-level active-job counts | 326,559        |
---------------------------------------------------------
### Top 10 skills by active-job count
--------------------------------------------------
| Rank | Skill      | Active jobs | Demand share |
|-----:|------------|------------:|-------------:|
| 1    | Python     | 23,931      | 31.3%        |
| 2    | SQL        | 18,413      | 24.1%        |
| 3    | AWS        | 16,514      | 21.6%        |
| 4    | CI/CD      | 15,959      | 20.9%        |
| 5    | Azure      | 14,895      | 19.5%        |
| 6    | REST APIs  | 11,862      | 15.5%        |
| 7    | Java       | 11,343      | 14.8%        |
| 8    | DevOps     | 9,804       | 12.8%        |
| 9    | JavaScript | 8,771       | 11.5%        |
| 10   | Docker     | 8,619       | 11.3%        |
--------------------------------------------------
A posting may mention multiple skills. Therefore, skill counts and shares can overlap; 326,559 is not a unique-job-posting total.

## Technology-domain analysis
----------------------------------------------------------------------------------------------------------------------------
| Domain                       | Skills | Total active-job mentions | Average active jobs per skill | Average demand share |
|------------------------------|-------:|--------------------------:|------------------------------:|---------------------:|
| DevOps & Infrastructure      | 10     | 64,554                    | 6,455.4                       | 8.45%                |
| Programming Languages        | 12     | 61,008                    | 5,084.0                       | 6.65%                |
| Databases & Search           | 9      | 42,604                    | 4,733.8                       | 6.19%                |
| Cloud Platforms              | 3      | 39,828                    | 13,276.0                      | 17.37%               |
| AI & Machine Learning        | 11     | 36,948                    | 3,358.9                       | 4.38%                |
| Backend Development & APIs   | 9      | 36,210                    | 4,023.3                       | 5.26%                |
| Data Engineering & Analytics | 8      | 21,123                    | 2,640.4                       | 3.45%                |
| Frontend Development         | 4      | 12,648                    | 3,162.0                       | 4.15%                |
| Software Testing & QA        | 6      | 7,288                     | 1,214.7                       | 1.58%                |
| Mobile Development           | 4      | 4,348                     | 1,087.0                       | 1.43%                |
| **Total**                    | **76** | **326,559**               | —                             | —                    |
----------------------------------------------------------------------------------------------------------------------------
Programming Languages has the most mapped skills (12). DevOps & Infrastructure has the highest summed skill-level count (64,554). Cloud Platforms has the highest average count per skill (13,276) and average demand share (17.37%). Domain totals are sums of skill-level counts, not unique postings.

## Salary analysis

The salary dataset has **27 category-level records**: 1 overall, 4 experience, 7 role-family, and 15 skill categories.

### Overall technology category
------------------------------------------
| Measure                    | Result    |
|----------------------------|----------:|
| Stated salary observations | 2,815     |
| Q1                         | ₹3.0 LPA  |
| Median                     | ₹7.0 LPA  |
| Q3                         | ₹19.3 LPA |
| IQR                        | ₹16.3 LPA |
------------------------------------------
IQR = Q3 − Q1 = ₹19.3 LPA − ₹3.0 LPA.

### Top 5 skill categories by median salary
----------------------------------------------------------------------------------
| Skill category | Observations | Q1 (LPA) | Median (LPA) | Q3 (LPA) | IQR (LPA) |
|----------------|-------------:|---------:|-------------:|---------:|----------:|
| Google (GCP)   | 323          | 9.0      | 18.5         | 28.5     | 19.5      |
| CI/CD          | 596          | 9.0      | 18.0         | 30.0     | 21.0      |
| Azure          | 443          | 8.0      | 17.5         | 27.5     | 19.5      |
| AWS            | 643          | 6.8      | 17.0         | 29.0     | 22.2      |
| LLMs           | 392          | 6.0      | 17.0         | 30.6     | 24.6      |
----------------------------------------------------------------------------------
Google Cloud (GCP) has the highest median among the listed skill categories: ₹18.5 LPA. Across all category types, the 9+ years experience category has the highest median: ₹32.0 LPA (154 observations). This is an experience category, not a skill category.

These are descriptive category-level stated salary quartiles. They do not establish that a skill causes higher pay or predict an individual's salary.

## Rule-based recommendation example

Example stated skills: Python, SQL, AWS, REST APIs. Target domain: **AI & Machine Learning**.
--------------------------------------------------------
| Rank | Suggested skill  | Active jobs | Demand share |
|-----:|------------------|------------:|-------------:|
| 1    | Machine Learning | 8,186       | 10.7%        |
| 2    | LLMs             | 7,566       | 9.9%         |
| 3    | Generative AI    | 6,689       | 8.7%         |
| 4    | RAG              | 4,381       | 5.7%         |
| 5    | LangChain        | 2,042       | 2.7%         |
--------------------------------------------------------
The recorded output filters to the selected domain, excludes skills stated in the example profile, and ranks the remaining skills using market-demand values. It is not a proficiency assessment, prerequisite map or job-readiness guarantee.

## Priority thresholds and reporting status

The defined bands are High (`>=20%`), Medium (`>=5%` and `<20%`), and Low (`<5%`). Earlier stored labels were inconsistent and the classification logic was corrected. Priority-category counts are omitted until the corrected classification has been propagated to and verified in final dependent exports.

## Interpretation limits

The results describe the supplied snapshots, not a live market feed. Aggregate skill counts can overlap. The data does not support unsupported claims about individual postings, employers, cities or job descriptions. Salary quartiles are descriptive category summaries, not individual salary predictions.
