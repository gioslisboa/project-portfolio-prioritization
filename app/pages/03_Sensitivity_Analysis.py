
from pathlib import Path

import pandas as pd
import streamlit as st


# Page configuration
st.set_page_config(
    page_title="Sensitivity Analysis",
    page_icon="📉",
    layout="wide",
)

st.title("Sensitivity Analysis")

st.write(
    "Analysis of ranking variability and score uncertainty "
    "based on Monte Carlo simulation."
)


# Project paths
ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data" / "processed"


# Data loading
@st.cache_data
def load_data():
    return pd.read_csv(
        DATA_DIR / "ahp_gaussian_monte_carlo_comparison.csv"
    )


portfolio = load_data()


# Key metrics
avg_std = portfolio["MC_Std"].mean()
avg_range = portfolio["MC_P05_P95_Range"].mean()
avg_rank_change = portfolio["Absolute_Rank_Change"].mean()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Score Std. Dev.",
    f"{avg_std:.4f}",
)

col2.metric(
    "Average P05–P95 Range",
    f"{avg_range:.4f}",
)

col3.metric(
    "Average Absolute Rank Change",
    f"{avg_rank_change:.2f}",
)


# Score uncertainty distribution
st.subheader("Monte Carlo Score Uncertainty")

st.write(
    "Distribution of project-level standard deviations "
    "across Monte Carlo simulation results."
)

std_distribution = (
    pd.cut(portfolio["MC_Std"], bins=20)
    .value_counts()
    .sort_index()
)

std_chart = std_distribution.rename_axis(
    "Standard Deviation Range"
).reset_index(name="Number of Projects")

std_chart["Standard Deviation Range"] = (
    std_chart["Standard Deviation Range"].astype(str)
)

st.bar_chart(
    std_chart,
    x="Standard Deviation Range",
    y="Number of Projects",
)


# Ranking stability
st.subheader("Ranking Stability")

st.write(
    "Projects with the largest absolute ranking changes "
    "between AHP-Gaussian and Monte Carlo."
)

most_affected = (
    portfolio
    .nlargest(20, "Absolute_Rank_Change")
    [
        [
            "Project_ID",
            "AHP_Gaussian_Rank",
            "MC_Rank",
            "Absolute_Rank_Change",
            "MC_Std",
        ]
    ]
)

st.dataframe(
    most_affected,
    use_container_width=True,
    hide_index=True,
)


# Score interval analysis
st.subheader("Monte Carlo Score Intervals")

st.write(
    "Comparison of the 5th, 50th and 95th percentiles "
    "for the 20 highest-ranked AHP-Gaussian projects."
)

top_projects = portfolio.nsmallest(
    20,
    "AHP_Gaussian_Rank",
).sort_values("AHP_Gaussian_Rank")

interval_data = top_projects[
    [
        "Project_ID",
        "MC_P05",
        "MC_P50",
        "MC_P95",
    ]
].set_index("Project_ID")

st.dataframe(
    interval_data,
    use_container_width=True,
)


# Interpretation
st.subheader("Interpretation")

st.write(
    "A higher standard deviation indicates greater variability "
    "in simulated project scores. A larger P05–P95 interval "
    "indicates a wider range of simulated outcomes."
)

st.write(
    "Ranking changes should be interpreted alongside score "
    "variability. A project may experience a ranking change "
    "without a substantial change in its simulated score."
)
