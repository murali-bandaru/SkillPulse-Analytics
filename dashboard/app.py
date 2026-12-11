# Phase 10: Interactive Dashboard Development

## 10.1 Installing and Verifying Streamlit
## 10.2 Creating the Dashboard Application
## 10.3 Loading Processed Datasets
## 10.4 Designing Dashboard Overview
## 10.5 Displaying Key Performance Indicators
## 10.6 Technology Skill Demand Visualization
## 10.7 Technology Domain Visualization
## 10.8 Salary Analysis Visualization
## 10.9 Interactive Student Skill Gap Analysis
## 10.10 Running the Dashboard


import streamlit as st
import pandas as pd
from pathlib import Path
import plotly.express as px

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load processed datasets
skills_df = pd.read_csv(BASE_DIR / "data"/"processed"/"skills_with_domains.csv")
salary_df = pd.read_csv(BASE_DIR /"data"/"processed"/"salary_cleaned.csv")
domain_demand = pd.read_csv(BASE_DIR /"data"/"processed"/"domain_demand_analysis.csv")

# Dashboard configuration
st.set_page_config(
    page_title="SkillPulse",
    page_icon="📊",
    layout="wide"
)

#==================================================================================================================

st.title("📊 SkillPulse")
st.subheader("India Tech Job Market Intelligence & Skill Gap Analysis")
st.markdown("""Explore technology skill demand,salary trends,technology domains and skill recommendations based on your existing skills.""")
st.divider()

col1,col2,col3,col4 = st.columns(4)

with col1:
    st.metric("Total Skills",len(skills_df))

with col2:
    st.metric("Technology Domains",skills_df["technology_domain"].nunique())

with col3:
    st.metric("Salary Categories",len(salary_df))

with col4:
    top_skill = skills_df.sort_values(by="active_jobs",ascending=False).iloc[0]["skill"]
    st.metric("Top Demanded Skill",top_skill)

st.header("1. Technology Skill Demand")
top_skills = skills_df.sort_values(by="active_jobs",ascending=False).head(10)
st.bar_chart(top_skills.set_index("skill")["active_jobs"])

st.dataframe(top_skills[["skill","active_jobs","share_of_tech_jobs_pct"]],use_container_width=True)
st.header("2. Technology Domain Analysis")
st.bar_chart(domain_demand.set_index("technology_domain")["average_active_jobs"])
st.dataframe(domain_demand,use_container_width=True)

st.header("3. Salary Analysis")
top_salary = salary_df.sort_values(by="median_lpa",ascending=False).head(10)
st.bar_chart(top_salary.set_index("group")["median_lpa"])

st.dataframe(top_salary[["group","stated_salaries","lower_quartile_lpa","median_lpa","upper_quartile_lpa"]],use_container_width=True)

#===============================================================================================================

st.subheader("Technology Domain Distribution")
domain_counts = skills_df["technology_domain"].value_counts()

st.plotly_chart(__import__("plotly.express").express.pie(names=domain_counts.index,values=domain_counts.values,title="Skill Distribution Across Technology Domains",hole=0),use_container_width=True)

st.subheader("Skill Priority Distribution")
priority_counts = skills_df["priority"].value_counts()

import plotly.express as px

fig = px.pie(
    names=priority_counts.index,
    values=priority_counts.values,
    hole=0.5,
    title="Distribution of Skill Priority Levels"
)

st.plotly_chart(fig,use_container_width=True)
st.subheader("Skill Demand Relationship")

fig = px.scatter(
    skills_df,
    x="active_jobs",
    y="share_of_tech_jobs_pct",
    hover_name="skill",
    color="technology_domain",
    title="Active Jobs vs Skill Demand Share",
    labels={
        "active_jobs": "Active Jobs",
        "share_of_tech_jobs_pct": "Demand Share (%)"
    }
)

st.plotly_chart(fig,use_container_width=True)
st.subheader("Technology Domain Demand Distribution")

fig = px.box(
    skills_df,
    x="technology_domain",
    y="active_jobs",
    color="technology_domain",
    title="Job Demand Distribution Across Domains"
)

fig.update_layout(
    xaxis_title="Technology Domain",
    yaxis_title="Active Jobs",
    showlegend=False
)

st.plotly_chart(fig, use_container_width=True)

#=============================================================================================
st.header("4. Student Skill Gap Analysis")
available_skills = sorted(skills_df["skill"].unique())
student_skills = st.multiselect("Select the skills you already know:",available_skills)

available_domains = sorted(skills_df["technology_domain"].unique())
target_domain = st.selectbox("Select your preferred technology domain:",available_domains)

if st.button("Generate Skill Recommendations"):

    domain_skills = skills_df[skills_df["technology_domain"] == target_domain].copy()
    known_skills = {skill.strip().lower()
        for skill in student_skills}

    recommendations = domain_skills[~domain_skills["skill"].str.strip().str.lower().isin(known_skills)]
    recommendations = recommendations.sort_values(by=["active_jobs","share_of_tech_jobs_pct"],ascending=False).head(5)

    if recommendations.empty:
        st.info("No additional skill recommendations found.")

    else:
        st.success("Your top 5 recommended skills:")
        st.dataframe(recommendations[["skill","active_jobs","share_of_tech_jobs_pct"]],use_container_width=True)
        st.bar_chart(recommendations.set_index("skill")["active_jobs"])

