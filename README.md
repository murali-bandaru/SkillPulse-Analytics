# SkillPulse – India Tech Job Market Intelligence & Skill Gap Analysis System

**An interactive data analytics project for exploring technology skill demand, salary trends, technology domains and student skill gaps in the Indian technology job market.**

---

## 1. Project Overview

SkillPulse is a Python-based data analytics project designed to analyze the Indian technology job market using publicly available aggregate datasets.

The project examines 76 technology skills across 10 technology domains, analyzes reported salary distributions, identifies high-demand skills and generates demand-informed skill recommendations based on a student's existing skills and selected career domain.

It combines data preprocessing, exploratory data analysis, statistical analysis and interactive visualization through a Streamlit dashboard.

### Project Highlights

- Analysis of 76 technology skills.
- Classification into 10 primary technology domains.
- Skill demand and salary distribution analysis.
- Rule-based skill priority classification.
- Student skill gap analysis and recommendations.
- Interactive Streamlit dashboard.
- Exportable analytical datasets and reports.

---

## 2. Problem Statement

Technology students often find it difficult to identify which technical skills are relevant to their preferred career domains.

Although information about technology skills and salaries is available from different sources, students may struggle to interpret market demand, compare technology domains and prioritize their learning.

SkillPulse addresses this problem by analyzing aggregate technology job-market data and presenting meaningful insights through statistical analysis and interactive visualizations.

---

## 3. Project Objectives

1. Analyze the demand for technology skills in India.
2. Identify the most demanded technology skills.
3. Classify skills into relevant technology domains.
4. Compare demand patterns across technology domains.
5. Analyze salary distributions using quartiles.
6. Classify skills according to project-defined demand thresholds.
7. Identify potential skill gaps based on an example student profile.
8. Generate demand-informed skill recommendations.
9. Present analytical findings through an interactive dashboard.

---

## 4. Technology Stack
------------------------------------------------------------
| Technology       | Purpose                                |
|------------------|----------------------------------------|
| Python           | Core programming and analysis          |
| Pandas           | Data manipulation and preprocessing    |
| NumPy            | Numerical operations                   |
| Matplotlib       | Data visualization                     |
| Seaborn          | Statistical visualization              |
| Plotly           | Interactive charts                     |
| Streamlit        | Interactive dashboard                  |
| Jupyter Notebook | Exploratory analysis and documentation |
-------------------------------------------------------------
---

## 5. Project Workflow

The project follows a structured data analytics workflow:

1. Environment Setup and Data Understanding
2. Data Quality Assessment
3. Data Preprocessing
4. Exploratory Data Analysis – Skill Demand
5. Salary Analysis
6. Skill Priority Analysis
7. Technology Domain Analysis
8. Student Skill Gap Analysis and Career Recommendations
9. Final Analysis and Results Export
10. Interactive Dashboard Development
11. Dashboard Testing and Validation

---

## 6. Key Features

### 6.1 Skill Demand Analysis

- Identifies the most demanded technology skills.
- Compares active-job counts and reported demand percentages.
- Examines the distribution of demand across 76 skills.

### 6.2 Salary Analysis

- Analyzes salary observations across different categories.
- Compares lower quartile, median and upper quartile values.
- Examines salary ranges using the interquartile range (IQR).

### 6.3 Skill Priority Classification

Classifies technology skills into three categories using project-defined demand thresholds:
------------------------------
| Priority | Demand Share    |
|----------|-----------------|
| High     | >= 20%          |
| Medium   | >= 5% and < 20% |
| Low      | < 5%            |
------------------------------
These thresholds are analytical rules defined for this project, not official industry standards.

### 6.4 Technology Domain Analysis

Groups the 76 skills into 10 primary technology domains and compares their aggregate demand patterns.

### 6.5 Student Skill Gap Analysis

Generates skill recommendations using:

- Existing student skills.
- Selected target technology domain.
- Market demand information.
- Rule-based recommendation logic.

The recommendations are intended to help students explore potential learning priorities.

### 6.6 Interactive Dashboard

The Streamlit dashboard provides interactive exploration of:

- Overall market statistics.
- Technology skill demand.
- Technology domain comparisons.
- Salary distributions.
- Student skill recommendations.

---

## 7. Visualizations

The project uses different visualization techniques to communicate analytical findings.

- Bar Charts – Comparing technology skill demand.
- Pie Charts – Showing categorical proportions.
- Donut Charts – Presenting percentage distributions.
- Scatter Plots – Exploring relationships between variables.
- Box Plots – Comparing salary distributions.
- Heatmaps – Examining domain and skill-priority patterns.

---
![skills demand] (visualizations/comparisons/technology_domain_distribution.png)

## 8. Project Structure

```text
Skill_pulse/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── 01_data_understanding.ipynb
│
├── dashboard/
│   └── app.py
│
├── visualizations/
│   ├── skill_demand/
│   ├── salary/
│   └── comparisons/
│
├── reports/
│   ├── data_quality_report/
│   ├── statistical_report/
│   └── findings/
│
├── documentation/
│   ├── screenshots/
│   └── data_sources.md
│
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

---

## 9. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/murali-bandaru/SkillPulse-Analytics.git
```

### Step 2: Navigate to the Project Directory

```bash
cd SkillPulse-Analytics
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your default browser.

---

## 10. Data Sources and Attribution

The project uses aggregate technology job-market datasets from Jobspiq.

**Source:** Jobspiq  
**Dataset Page:** https://jobspiq.in/data
------------------------------------------------------------------
| Dataset                 | Snapshot Date   | Observation Window |
|-------------------------|-----------------|--------------------|
| Technology Skill Demand | 1 December 2026 | 30 days            |
| Technology Salary Data  | 1 December 2026 | 90 days            |
------------------------------------------------------------------
The dataset attribution information identifies Jobspiq and CC BY 4.0.

Users should verify the source's current licence terms and required attribution before redistributing the original datasets.

---

## 11. Limitations

- The datasets represent aggregate market information rather than individual job postings.
- Skill-level active-job counts may overlap because one job posting can mention multiple skills.
- Demand percentages should not be added together as mutually exclusive market shares.
- Salary quartiles describe reported observations and do not guarantee actual compensation.
- Technology domain classifications represent the project's primary-domain mapping.
- Skill priority thresholds are project-defined analytical criteria.
- Student recommendations are rule-based and depend on the supplied skill profile and selected domain.
- The recommendation system does not measure actual proficiency, experience or job readiness.
- The analysis represents the available dataset snapshots and observation windows, not a continuous live market feed.

---

## 12. Future Enhancements

- Deploy the Streamlit dashboard online.
- Add historical datasets for demand trend analysis.
- Improve skill recommendations using domain relationships and prerequisite knowledge.
- Introduce additional technology job-market datasets.
- Expand dashboard filtering and comparative analysis.
- Improve automated data validation and reporting.

---

## 13. Author

**Bandaru Murali**  
CSE (Artificial Intelligence & Machine Learning) Undergraduate

Interests: Data Analytics | Python |Artificial Intelligence & Machine Learning | Data Visualization

**GitHub:** https://github.com/murali-bandaru

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
