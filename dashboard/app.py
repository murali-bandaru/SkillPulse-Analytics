import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="SkillPulse | Tech Market Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"


# ============================================================
# 2. PROFESSIONAL UI STYLING
# ============================================================

st.markdown("""
<style>

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .main-title {
        font-size: 2.5rem;
        font-weight: 750;
        letter-spacing: -1px;
    }

    .subtitle {
        font-size: 1rem;
        color: #8A94A6;
        margin-bottom: 1.5rem;
    }

    .section-description {
        color: #8A94A6;
        font-size: 0.95rem;
        margin-bottom: 1rem;
    }

    div[data-testid="stMetric"] {
        background: rgba(128, 128, 128, 0.07);
        border: 1px solid rgba(128, 128, 128, 0.18);
        padding: 18px;
        border-radius: 12px;
    }

    div[data-testid="stMetricLabel"] {
        font-size: 0.9rem;
    }

    .insight-box {
        padding: 16px;
        border-radius: 10px;
        background: rgba(128, 128, 128, 0.07);
        border: 1px solid rgba(128, 128, 128, 0.18);
        margin-bottom: 12px;
    }

    .footer {
        text-align: center;
        color: #8A94A6;
        padding-top: 30px;
        font-size: 0.85rem;
    }

</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. DATA LOADING AND CACHING
# ============================================================

@st.cache_data
def load_data():

    skills = pd.read_csv(
        DATA_DIR / "skills_with_domains.csv"
    )

    salary = pd.read_csv(
        DATA_DIR / "salary_cleaned.csv"
    )

    domains = pd.read_csv(
        DATA_DIR / "domain_demand_analysis.csv"
    )

    return skills, salary, domains


try:
    skills_df, salary_df, domain_demand = load_data()

except Exception as error:
    st.error(f"Unable to load project datasets: {error}")
    st.stop()


# Validate required columns

required_columns = {
    "skills": [
        "skill",
        "active_jobs",
        "share_of_tech_jobs_pct",
        "technology_domain",
        "priority"
    ],
    "salary": [
        "group",
        "stated_salaries",
        "lower_quartile_lpa",
        "median_lpa",
        "upper_quartile_lpa"
    ],
    "domains": [
        "technology_domain",
        "average_active_jobs"
    ]
}

for column in required_columns["skills"]:
    if column not in skills_df.columns:
        st.error(f"Missing column in skills dataset: {column}")
        st.stop()

for column in required_columns["salary"]:
    if column not in salary_df.columns:
        st.error(f"Missing column in salary dataset: {column}")
        st.stop()

for column in required_columns["domains"]:
    if column not in domain_demand.columns:
        st.error(f"Missing column in domain dataset: {column}")
        st.stop()


# ============================================================
# 4. DATA PREPARATION
# ============================================================

skills_df["active_jobs"] = pd.to_numeric(
    skills_df["active_jobs"], errors="coerce"
)

skills_df["share_of_tech_jobs_pct"] = pd.to_numeric(
    skills_df["share_of_tech_jobs_pct"], errors="coerce"
)

salary_df["median_lpa"] = pd.to_numeric(
    salary_df["median_lpa"], errors="coerce"
)

salary_df["lower_quartile_lpa"] = pd.to_numeric(
    salary_df["lower_quartile_lpa"], errors="coerce"
)

salary_df["upper_quartile_lpa"] = pd.to_numeric(
    salary_df["upper_quartile_lpa"], errors="coerce"
)

domain_demand["average_active_jobs"] = pd.to_numeric(
    domain_demand["average_active_jobs"], errors="coerce"
)

skills_df = skills_df.dropna(
    subset=["skill", "active_jobs", "technology_domain"]
)

salary_df = salary_df.dropna(
    subset=["group", "median_lpa"]
)

domain_demand = domain_demand.dropna(
    subset=["technology_domain", "average_active_jobs"]
)

skills_df["skill"] = skills_df["skill"].astype(str)
skills_df["technology_domain"] = (
    skills_df["technology_domain"].astype(str)
)


# ============================================================
# 5. HEADER
# ============================================================

st.markdown(
    '<div class="main-title">📊 SkillPulse</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'India Tech Job Market Intelligence & Skill Gap Analysis'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("""
Explore technology skill demand, salary distributions,
technology domains and demand-informed skill recommendations.
""")

st.divider()


# ============================================================
# 6. EXECUTIVE OVERVIEW
# ============================================================

total_skills = skills_df["skill"].nunique()

total_domains = skills_df["technology_domain"].nunique()

salary_categories = salary_df["group"].nunique()

top_skill = (
    skills_df.sort_values(
        "active_jobs", ascending=False
    ).iloc[0]["skill"]
)

top_skill_jobs = (
    skills_df.sort_values(
        "active_jobs", ascending=False
    ).iloc[0]["active_jobs"]
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Technology Skills", f"{total_skills}")

with col2:
    st.metric("Technology Domains", f"{total_domains}")

with col3:
    st.metric("Salary Categories", f"{salary_categories}")

with col4:
    st.metric("Top Demanded Skill", top_skill)


st.markdown("### Market Snapshot")

st.markdown(
    '<div class="section-description">'
    'A high-level overview of the technology job market.'
    '</div>',
    unsafe_allow_html=True
)

overview_col1, overview_col2 = st.columns(2)

with overview_col1:

    st.markdown("#### Most demanded technologies")

    top_five = (
        skills_df.sort_values(
            "active_jobs", ascending=False
        ).head(5)
    )

    for _, row in top_five.iterrows():

        st.markdown(
            f"""
            <div class="insight-box">
                <strong>{row['skill']}</strong>
                <br>
                {row['active_jobs']:,.0f} active job mentions
            </div>
            """,
            unsafe_allow_html=True
        )


with overview_col2:

    st.markdown("#### Salary overview")

    median_salary = salary_df["median_lpa"].median()

    highest_salary = salary_df.loc[
        salary_df["median_lpa"].idxmax()
    ]

    st.metric(
        "Median of category-level median salaries",
        f"₹{median_salary:.2f} LPA"
    )

    st.metric(
        "Highest category median salary",
        f"₹{highest_salary['median_lpa']:.2f} LPA",
        help=f"Category: {highest_salary['group']}"
    )

    st.caption(
        "These are descriptive category-level statistics, "
        "not individual salary predictions."
    )


st.divider()

st.divider()

st.subheader("📌 Key Market Insights")

# Highest demand skill
highest_demand = skills_df.loc[
    skills_df["active_jobs"].idxmax()
]

# Highest salary category
highest_salary = salary_df.loc[
    salary_df["median_lpa"].idxmax()
]

# Most represented technology domain
largest_domain = skills_df[
    "technology_domain"
].value_counts().idxmax()

col1, col2, col3 = st.columns(3)

with col1:
    st.info(
        f"""
        **Highest Demand Skill**

        {highest_demand['skill']}

        {highest_demand['active_jobs']:,.0f} active job mentions.
        """
    )

with col2:
    st.success(
        f"""
        **Highest Median Salary Category**

        {highest_salary['group']}

        ₹{highest_salary['median_lpa']:.2f} LPA.
        """
    )

with col3:
    st.warning(
        f"""
        **Largest Skill Domain**

        {largest_domain}

        Based on the number of skills represented.
        """
    )

# ============================================================
# 7. DASHBOARD NAVIGATION
# ============================================================

overview_tab, demand_tab, salary_tab, domain_tab, advisor_tab , explorer_tab = st.tabs(
    [
        "🏠 Overview",
        "📈 Skill Demand",
        "💰 Salary Intelligence",
        "🌐 Technology Landscape",
        "🎯 Student Skill Advisor",
        "🔎 Data Explorer"
    ]
)


# ============================================================
# 8. SKILL DEMAND INTELLIGENCE
# ============================================================

with demand_tab:

    st.header("Technology Skill Demand")

    st.markdown(
        "Explore technology demand across the analyzed skill dataset."
    )

    top_n = st.slider(
        "Number of skills to display",
        min_value=5,
        max_value=min(30, len(skills_df)),
        value=min(10, len(skills_df))
    )

    domain_filter = st.selectbox(
        "Filter by technology domain",
        ["All Domains"] + sorted(
            skills_df["technology_domain"].unique().tolist()
        )
    )

    filtered_skills = skills_df.copy()

    if domain_filter != "All Domains":

        filtered_skills = filtered_skills[
            filtered_skills["technology_domain"] == domain_filter
        ]

    top_skills = (
        filtered_skills.sort_values(
            "active_jobs", ascending=False
        ).head(top_n)
    )

    if top_skills.empty:

        st.info("No skill records found for this selection.")

    else:

        fig = px.bar(
            top_skills.sort_values("active_jobs"),
            x="active_jobs",
            y="skill",
            orientation="h",
            color="share_of_tech_jobs_pct",
            color_continuous_scale="Blues",
            hover_data=["share_of_tech_jobs_pct"],
            title="Most Demanded Technology Skills",
            labels={
                "active_jobs": "Active Job Mentions",
                "skill": "Technology Skill",
                "share_of_tech_jobs_pct": "Demand Share (%)"
            }
        )

        fig.update_layout(
            height=550,
            template="plotly_white",
            yaxis_title=None
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Skill Demand Details")

        st.dataframe(
            top_skills[
                [
                    "skill",
                    "technology_domain",
                    "active_jobs",
                    "share_of_tech_jobs_pct",
                    "priority"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    st.download_button(
    label="⬇️ Download Skill Demand Report",
    data=top_skills.to_csv(index=False).encode("utf-8"),
    file_name="skillpulse_skill_demand.csv",
    mime="text/csv"
)

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Skill Priority Distribution")

        priority_counts = skills_df["priority"].value_counts()

        fig = px.pie(
            names=priority_counts.index,
            values=priority_counts.values,
            hole=0.55,
            title="Priority Classification"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.subheader("Skill Demand Relationship")

        fig = px.scatter(
            skills_df,
            x="active_jobs",
            y="share_of_tech_jobs_pct",
            color="technology_domain",
            hover_name="skill",
            title="Active Jobs vs Demand Share",
            labels={
                "active_jobs": "Active Job Mentions",
                "share_of_tech_jobs_pct": "Demand Share (%)"
            }
        )

        st.plotly_chart(fig, use_container_width=True)


# ============================================================
# 9. SALARY INTELLIGENCE
# ============================================================

with salary_tab:

    st.header("Salary Intelligence")

    st.markdown(
        "Compare salary distributions across technology categories."
    )

    top_salary = (
        salary_df.sort_values(
            "median_lpa", ascending=False
        ).head(15)
    )

    fig = px.bar(
        top_salary.sort_values("median_lpa"),
        x="median_lpa",
        y="group",
        orientation="h",
        color="median_lpa",
        color_continuous_scale="Viridis",
        title="Top 15 Categories by Median Salary",
        labels={
            "median_lpa": "Median Salary (LPA)",
            "group": "Technology Category"
        }
    )

    fig.update_layout(
        height=600,
        yaxis_title=None
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Salary Quartile Comparison")

    salary_comparison = salary_df[
        [
            "group",
            "lower_quartile_lpa",
            "median_lpa",
            "upper_quartile_lpa"
        ]
    ].melt(
        id_vars="group",
        var_name="Salary Metric",
        value_name="Salary (LPA)"
    )

    fig = px.bar(
        salary_comparison,
        x="group",
        y="Salary (LPA)",
        color="Salary Metric",
        barmode="group",
        title="Salary Quartile Distribution",
        labels={"group": "Technology Category"}
    )

    fig.update_layout(
        xaxis_tickangle=-45,
        height=550
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Salary Dataset")

    st.dataframe(
        salary_df[
            [
                "group",
                "stated_salaries",
                "lower_quartile_lpa",
                "median_lpa",
                "upper_quartile_lpa"
            ]
        ].sort_values(
            "median_lpa", ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Salary quartiles represent category-level descriptive statistics. "
        "They should not be interpreted as guaranteed compensation."
    )

st.download_button(
    label="⬇️ Download Salary Analysis Report",
    data=salary_df.to_csv(index=False).encode("utf-8"),
    file_name="skillpulse_salary_analysis.csv",
    mime="text/csv"
)
# ============================================================
# 10. TECHNOLOGY LANDSCAPE
# ============================================================

with domain_tab:

    st.header("Technology Domain Analysis")

    st.markdown(
        "Understand how technology skills are distributed "
        "across different domains."
    )

    col1, col2 = st.columns(2)

    with col1:

        domain_counts = (
            skills_df["technology_domain"].value_counts()
        )

        fig = px.pie(
            names=domain_counts.index,
            values=domain_counts.values,
            hole=0.5,
            title="Skill Distribution Across Domains"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        domain_sorted = domain_demand.sort_values(
            "average_active_jobs", ascending=True
        )

        fig = px.bar(
            domain_sorted,
            x="average_active_jobs",
            y="technology_domain",
            orientation="h",
            color="average_active_jobs",
            color_continuous_scale="Blues",
            title="Average Active Jobs by Domain",
            labels={
                "average_active_jobs": "Average Active Jobs",
                "technology_domain": "Technology Domain"
            }
        )

        fig.update_layout(yaxis_title=None)

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Skill Demand Distribution Across Domains")

    fig = px.box(
        skills_df,
        x="technology_domain",
        y="active_jobs",
        color="technology_domain",
        hover_name="skill",
        title="Distribution of Skill-Level Job Mentions"
    )

    fig.update_layout(
        xaxis_tickangle=-45,
        showlegend=False,
        height=550
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Domain Analysis Dataset")

    st.dataframe(
        domain_demand,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Domain totals and skill-level mentions may overlap. "
        "They do not represent unique job postings."
    )

st.download_button(
    label="⬇️ Download Domain Analysis Report",
    data=domain_demand.to_csv(index=False).encode("utf-8"),
    file_name="skillpulse_domain_analysis.csv",
    mime="text/csv"
)
# ============================================================
# 11. STUDENT SKILL ADVISOR
# ============================================================

with advisor_tab:

    st.header("Student Skill Gap Advisor")

    st.markdown("""
    Identify additional skills worth exploring based on your
    existing skills, selected career domain and observed market demand.
    """)

    available_skills = sorted(
        skills_df["skill"].unique().tolist()
    )

    available_domains = sorted(
        skills_df["technology_domain"].unique().tolist()
    )

    st.subheader("Build Your Skill Profile")

    student_skills = st.multiselect(
        "Select the technical skills you already know",
        available_skills,
        placeholder="Choose your existing skills..."
    )

    target_domain = st.selectbox(
        "Choose your target technology domain",
        available_domains
    )

    if st.button(
        "Generate Skill Recommendations",
        type="primary",
        use_container_width=True
    ):

        domain_skills = skills_df[
            skills_df["technology_domain"] == target_domain
        ].copy()

        known_skills = {
            skill.strip().lower()
            for skill in student_skills
        }

        recommendations = domain_skills[
            ~domain_skills["skill"].str.strip().str.lower().isin(
                known_skills
            )
        ]

        recommendations = recommendations.sort_values(
            by=["active_jobs", "share_of_tech_jobs_pct"],
            ascending=False
        ).head(5)

        st.divider()

        if recommendations.empty:

            st.info(
                "No additional skill recommendations were found."
            )

        else:

            st.success(
                f"Top recommendations for {target_domain}"
            )

            st.markdown(
                "These recommendations are based on observed "
                "skill demand, not individual proficiency assessment."
            )

            st.dataframe(
                recommendations[
                    [
                        "skill",
                        "active_jobs",
                        "share_of_tech_jobs_pct",
                        "priority"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
    label="⬇️ Download My Skill Recommendations",
    data=recommendations.to_csv(index=False).encode("utf-8"),
    file_name="skillpulse_skill_recommendations.csv",
    mime="text/csv"
)


            fig = px.bar(
                recommendations.sort_values("active_jobs"),
                x="active_jobs",
                y="skill",
                orientation="h",
                color="share_of_tech_jobs_pct",
                color_continuous_scale="Blues",
                title="Recommended Skills by Market Demand",
                labels={
                    "active_jobs": "Active Job Mentions",
                    "skill": "Recommended Skill",
                    "share_of_tech_jobs_pct": "Demand Share (%)"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.info(
                "These are demand-informed suggestions. "
                "Consider your interests, career goals and "
                "existing proficiency before selecting skills to learn."
            )
# st.download_button(
#     label="⬇️ Download My Skill Recommendations",
#     data=recommendations.to_csv(index=False).encode("utf-8"),
#     file_name="skillpulse_skill_recommendations.csv",
#     mime="text/csv"
# )


# ============================================================
# DATA EXPLORER
# ============================================================

with explorer_tab:
    st.header("Interactive Data Explorer")
    st.markdown("Explore and filter the underlying technology skill dataset.")

    domains = sorted(skills_df["technology_domain"].dropna().unique())

    selected_domains = st.multiselect(
        "Select technology domains",
        options=domains,
        default=domains
    )

    min_jobs = int(skills_df["active_jobs"].min())
    max_jobs = int(skills_df["active_jobs"].max())

    if min_jobs < max_jobs:
        job_range = st.slider(
            "Active job mentions range",
            min_value=min_jobs,
            max_value=max_jobs,
            value=(min_jobs, max_jobs)
        )
    else:
        job_range = (min_jobs, max_jobs)

    explorer_df = skills_df[
        skills_df["technology_domain"].isin(selected_domains)
        & skills_df["active_jobs"].between(job_range[0], job_range[1])
    ]

    st.divider()
    st.subheader("Filtered Dataset")
    st.metric("Matching Skills", len(explorer_df))
    st.dataframe(explorer_df, use_container_width=True, hide_index=True)

    st.download_button(
        label="⬇️ Download Filtered Dataset",
        data=explorer_df.to_csv(index=False).encode("utf-8"),
        file_name="skillpulse_filtered_dataset.csv",
        mime="text/csv"
    )
# ============================================================
# DATASET INFORMATION & METHODOLOGY
# ============================================================

with st.expander("📚 Dataset Information & Methodology"):

    st.markdown("""
    ### Data Sources

    SkillPulse uses processed technology skill-demand
    and salary datasets from Jobspiq.

    Source: https://jobspiq.in/data

    ### Analytical Methodology

    - Skill demand analysis uses active job mention counts.
    - Demand percentages represent the supplied dataset's
      skill-level demand shares.
    - Salary analysis uses category-level salary quartiles.
    - Technology domains group related technical skills.
    - Student recommendations use a transparent,
      rule-based demand ranking approach.

    ### Skill Priority Classification

    The project uses the following thresholds:

    | Priority | Demand Share |
    |---|---|
    | High | >= 20% |
    | Medium | >= 5% and < 20% |
    | Low | < 5% |

    ### Important Limitations

    - Skill mentions may overlap across job postings.
    - Domain totals do not represent unique job postings.
    - Salary statistics are descriptive, not salary guarantees.
    - Recommendations do not measure individual proficiency.
    - The recommendation engine is rule-based, not an ML model.
    """)

# ============================================================
# 12. FOOTER
# ============================================================

st.divider()

st.markdown("""
<div class="footer">
    <strong>SkillPulse</strong><br>
    India Tech Job Market Intelligence & Skill Gap Analysis<br>
    Built using Python, Pandas, Plotly and Streamlit
</div>
""", unsafe_allow_html=True)