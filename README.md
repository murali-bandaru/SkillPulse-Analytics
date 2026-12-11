# SkillPulse – India Tech Job Market Intelligence & Skill Gap Analysis

## Project Overview

SkillPulse is a data analytics project designed to analyze technology skill demand and salary trends in the Indian technology job market.

The project explores 76 technology skills across 10 technology domains and provides demand-informed skill recommendations based on a student's existing skills and preferred career domain.

It combines Python-based data analysis, data visualization, and an interactive Streamlit dashboard.

## Project Objectives

- Analyze the demand for technology skills in India.
- Identify highly demanded technology skills.
- Compare job demand across technology domains.
- Analyze salary trends using salary quartiles.
- Classify technology skills into different domains.
- Identify potential skill gaps based on existing skills.
- Provide demand-informed skill recommendations through an interactive dashboard.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn
- Streamlit
- Jupyter Notebook

## Project Workflow

1. Data Understanding
2. Data Quality Assessment
3. Data Preprocessing
4. Exploratory Data Analysis
5. Salary Analysis
6. Skill Priority Analysis
7. Technology Domain Analysis
8. Student Skill Gap Analysis
9. Analytical Results Export
10. Interactive Dashboard Development
11. Dashboard Testing and Validation

## Key Features

### Skill Demand Analysis
Identifies technology skills with higher reported job demand.

### Salary Analysis
Examines salary categories using lower quartile, median, and upper quartile values.

### Technology Domain Analysis
Categorizes 76 technology skills into 10 primary technology domains.

### Skill Priority Analysis
Classifies skills into High, Medium, and Low priority using project-defined demand thresholds.

### Student Skill Gap Analysis
Provides demand-informed skill suggestions based on existing skills and a selected technology domain.

### Interactive Dashboard
Allows users to explore skill demand, salary trends, technology domains, and skill recommendations.

## Visualizations

The project uses:

- Bar Charts
- Pie Charts
- Donut Charts
- Scatter Plots
- Box Plots
- Heatmaps

## Project Structure

```text
Skill_pulse/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── code_blocks.ipynb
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
│   |__project_charter.md
|
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Installation and Execution

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Skill_pulse
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows:

```powershell
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Dashboard

```bash
streamlit run dashboard/app.py
```

## Data Sources

The project uses publicly available aggregate datasets from Jobspiq.

The original dataset source, snapshot date, observation window, and applicable licensing information should be documented here before publication.

## Important Notes and Limitations

- The datasets contain aggregate job-market information rather than individual job postings.
- Active job counts across skills should not be interpreted as unique job postings.
- Skill demand percentages may overlap.
- Salary values represent reported salary quartiles, not guaranteed salaries.
- Skill priority thresholds are defined for this project and are not official industry standards.
- Skill recommendations are demand-informed suggestions, not formal assessments of job readiness.

## Future Improvements

- Add more interactive dashboard filters.
- Improve personalized skill recommendation logic.
- Integrate additional job-market datasets.
- Add historical data to analyze demand trends over time.
- Deploy the dashboard online.

## Author

Bandaru Murali - CSE (AI & ML) Undergraduate

Data Analytics | Python | SQL | Data Visualization