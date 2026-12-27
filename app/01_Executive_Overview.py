
from pathlib import Path

import pandas as pd
import streamlit as st


# --------------------------------------------------
# 1. Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Project Portfolio Prioritization",
    page_icon="📊",
    layout="wide",
)


# --------------------------------------------------
# 2. Project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "processed"


# --------------------------------------------------
# 3. Load processed data
# --------------------------------------------------

@st.cache_data
def load_data():

    comparison = pd.read_csv(
        DATA_PATH / "ahp_monte_carlo_comparison.csv"
    )

    gaussian = pd.read_csv(
        DATA_PATH / "ahp_gaussian_ranking.csv"
    )

    weights = pd.read_csv(
        DATA_PATH / "ahp_gaussian_weights.csv"
    )

    return comparison, gaussian, weights


try:
    comparison, gaussian, weights = load_data()

except FileNotFoundError as error:
    st.error(f"Required data file not found: {error}")
    st.stop()


# --------------------------------------------------
# 4. Prepare portfolio data
# --------------------------------------------------

portfolio = comparison.merge(
    gaussian[
        ["Project_ID", "AHP_Gaussian_Rank", "AHP_Gaussian_Score"]
    ],
    on="Project_ID",
    how="inner",
)

portfolio = portfolio.sort_values("AHP_Rank")


# --------------------------------------------------
# 5. Calculate portfolio indicators
# --------------------------------------------------

total_projects = portfolio["Project_ID"].nunique()

total_criteria = len(weights)

spearman_correlation = portfolio[
    ["AHP_Rank", "MC_Rank"]
].corr(method="spearman").iloc[0, 1]

ahp_top_20 = set(
    portfolio.nsmallest(20, "AHP_Rank")["Project_ID"]
)

mc_top_20 = set(
    portfolio.nsmallest(20, "MC_Rank")["Project_ID"]
)

top_20_overlap = (
    len(ahp_top_20.intersection(mc_top_20)) / 20
) * 100

average_uncertainty = portfolio["MC_Std"].mean()


# --------------------------------------------------
# 6. Executive overview
# --------------------------------------------------

st.title("Project Portfolio Prioritization")

st.caption(
    "A data-driven approach to project prioritization "
    "under uncertainty."
)

st.divider()


# --------------------------------------------------
# 7. Portfolio KPIs
# --------------------------------------------------

st.subheader("Portfolio Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Projects Analyzed",
    f"{total_projects:,}",
)

col2.metric(
    "Evaluation Criteria",
    total_criteria,
)

col3.metric(
    "AHP × Monte Carlo Correlation",
    f"{spearman_correlation:.4f}",
)

col4.metric(
    "Top-20 Overlap",
    f"{top_20_overlap:.1f}%",
)


st.divider()


# --------------------------------------------------
# 8. Top priority projects
# --------------------------------------------------

st.subheader("Top Priority Projects")

top_projects = portfolio.nsmallest(
    10,
    "AHP_Rank",
)[
    [
        "Project_ID",
        "AHP_Rank",
        "AHP_Gaussian_Rank",
        "MC_Rank",
        "AHP_Score",
        "MC_Mean",
        "MC_Std",
    ]
].copy()

top_projects.columns = [
    "Project",
    "AHP Rank",
    "AHP-Gaussian Rank",
    "Monte Carlo Rank",
    "AHP Score",
    "MC Mean Score",
    "MC Score Std",
]

st.dataframe(
    top_projects,
    use_container_width=True,
    hide_index=True,
)


st.divider()


# --------------------------------------------------
# 9. Ranking comparison
# --------------------------------------------------

st.subheader("Ranking Comparison")

col1, col2 = st.columns(2)

with col1:

    st.markdown("**Top 10 Projects — AHP**")

    top_10_chart = (
        portfolio.nsmallest(10, "AHP_Rank")
        .set_index("Project_ID")[["AHP_Score"]]
    )

    st.bar_chart(top_10_chart)


with col2:

    st.markdown("**AHP Rank vs Monte Carlo Rank**")

ranking_chart = portfolio[
    ["AHP_Rank", "MC_Rank"]
]

st.scatter_chart(
    ranking_chart,
    x="AHP_Rank",
    y="MC_Rank",
)


st.divider()


# --------------------------------------------------
# 10. Uncertainty analysis
# --------------------------------------------------

st.subheader("Portfolio Uncertainty")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Average Monte Carlo Score Std",
        f"{average_uncertainty:.4f}",
    )

    st.write(
        "Average standard deviation of simulated project scores."
    )

with col2:

    st.markdown("**Monte Carlo Score Distribution**")

    st.bar_chart(
        portfolio["MC_Std"].describe().to_frame(
            name="Score Standard Deviation"
        )
    )


st.divider()


# --------------------------------------------------
# 11. Decision insights
# --------------------------------------------------

st.subheader("Executive Insights")

st.write(
    f"The analysis evaluated {total_projects:,} projects "
    f"using {total_criteria} evaluation criteria."
)

st.write(
    f"The Spearman correlation between AHP and Monte Carlo "
    f"rankings is {spearman_correlation:.4f}, indicating "
    "a high degree of ranking agreement."
)

st.write(
    f"The Top-20 overlap between the two methods is "
    f"{top_20_overlap:.1f}%."
)

st.write(
    "The AHP-Gaussian method provides an additional "
    "perspective by incorporating criterion variability "
    "into the weighting process."
)
