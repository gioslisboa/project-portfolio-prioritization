
from pathlib import Path

import pandas as pd
import streamlit as st


# Page configuration
st.set_page_config(
    page_title="Ranking Analysis",
    page_icon="📈",
    layout="wide",
)

st.title("Ranking Analysis")
st.write(
    "Comparison of project prioritization results "
    "across AHP, AHP-Gaussian and Monte Carlo methods."
)


# Project paths
ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data" / "processed"


# Data loading
@st.cache_data
def load_data():
    comparison = pd.read_csv(
        DATA_DIR / "ahp_monte_carlo_comparison.csv"
    )

    gaussian = pd.read_csv(
        DATA_DIR / "ahp_gaussian_ranking.csv"
    )

    portfolio = comparison.merge(
        gaussian,
        on="Project_ID",
        how="inner",
    )

    return portfolio


portfolio = load_data()


# Method selection
method_options = {
    "AHP": "AHP_Rank",
    "AHP-Gaussian": "AHP_Gaussian_Rank",
    "Monte Carlo": "MC_Rank",
}

selected_method = st.selectbox(
    "Select ranking method",
    options=list(method_options.keys()),
)

rank_column = method_options[selected_method]


# Ranking table
st.subheader(f"Top 20 Projects — {selected_method}")

top_projects = (
    portfolio
    .sort_values(rank_column)
    [["Project_ID", rank_column]]
    .head(20)
    .rename(columns={rank_column: "Rank"})
)

st.dataframe(
    top_projects,
    use_container_width=True,
    hide_index=True,
)


# Ranking comparison
st.subheader("AHP vs. Monte Carlo")

st.write(
    "Each point represents one project. "
    "Projects closer to the diagonal have more similar "
    "positions in both rankings."
)

ranking_chart = portfolio[
    ["AHP_Rank", "MC_Rank"]
]

st.scatter_chart(
    ranking_chart,
    x="AHP_Rank",
    y="MC_Rank",
)


# Ranking differences
st.subheader("Ranking Differences")

st.write(
    "Positive values indicate a worse ranking position "
    "under Monte Carlo, while negative values indicate "
    "an improved ranking position."
)

rank_distribution = (
    portfolio["Rank_Difference"]
    .value_counts()
    .sort_index()
    .rename_axis("Ranking Difference")
    .reset_index(name="Number of Projects")
)

st.bar_chart(
    rank_distribution,
    x="Ranking Difference",
    y="Number of Projects",
)
