
import streamlit as st
import pandas as pd


# Page configuration
st.set_page_config(
    page_title="Methodology",
    page_icon="📚",
    layout="wide",
)


# Page header
st.title("Methodology")

st.write(
    "Analytical framework used to evaluate and prioritize "
    "a portfolio of software projects under uncertainty."
)


# Project overview
st.header("Project Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Projects Analyzed", "4,000")
col2.metric("Evaluation Criteria", "6")
col3.metric("Methods Applied", "3")

st.write(
    """
    This project develops a data-driven framework for project
    portfolio prioritization. It combines Multi-Criteria
    Decision Analysis (MCDA) with Monte Carlo simulation to
    compare project rankings and assess their robustness
    under uncertainty.
    """
)


# Evaluation criteria
st.header("Evaluation Criteria")

st.write(
    "Six criteria are considered in the prioritization model. "
    "Each criterion represents a different dimension of project "
    "cost, feasibility, performance, or risk."
)

criteria = [
    {
        "criterion": "Project Budget",
        "variable": "Project_Budget_USD",
        "objective": "Minimize",
        "description": "Estimated financial investment required."
    },
    {
        "criterion": "Estimated Timeline",
        "variable": "Estimated_Timeline_Months",
        "objective": "Minimize",
        "description": "Expected project implementation duration."
    },
    {
        "criterion": "Complexity",
        "variable": "Complexity_Score",
        "objective": "Minimize",
        "description": "Technical and operational complexity."
    },
    {
        "criterion": "Previous Delivery Success Rate",
        "variable": "Previous_Delivery_Success_Rate",
        "objective": "Maximize",
        "description": "Historical success rate of project delivery."
    },
    {
        "criterion": "Resource Availability",
        "variable": "Resource_Availability",
        "objective": "Maximize",
        "description": "Availability of resources required for execution."
    },
    {
        "criterion": "Historical Risk Incidents",
        "variable": "Historical_Risk_Incidents",
        "objective": "Minimize",
        "description": "Number of previously recorded risk incidents."
    },
]

criteria_df = pd.DataFrame(criteria).rename(
    columns={
        "criterion": "Criterion",
        "variable": "Dataset Variable",
        "objective": "Objective",
        "description": "Description",
    }
)

st.dataframe(
    criteria_df,
    use_container_width=True,
    hide_index=True,
)


# Methodological framework
st.header("Analytical Methods")

with st.expander("1. Analytic Hierarchy Process (AHP)", expanded=True):
    st.write(
        """
        AHP is a Multi-Criteria Decision Analysis method used
        to structure decision problems and derive criterion
        weights through pairwise comparisons.

        In this project, AHP provides a baseline prioritization
        model. The resulting weights are combined with normalized
        project performance across the evaluation criteria to
        calculate project scores and rankings.
        """
    )

with st.expander("2. AHP-Gaussian"):
    st.write(
        """
        The AHP-Gaussian approach extends the baseline weighting
        framework by incorporating Gaussian factors derived from
        the statistical characteristics of the criteria.

        The implementation combines AHP weights with normalized
        Gaussian factors to obtain adjusted criterion weights.

        This approach provides an additional perspective on
        project prioritization by incorporating the distribution
        of criterion values into the weighting process.
        """
    )

with st.expander("3. Monte Carlo Simulation"):
    st.write(
        """
        Monte Carlo simulation evaluates how variations in
        project criteria affect the resulting project scores
        and rankings.

        The implementation uses an uncertainty model based on
        the observed variability of the dataset. Simulated
        values are generated using normal distributions and
        constrained to valid ranges.

        The simulation produces score distributions and
        statistical measures, including the mean, standard
        deviation, and the 5th, 50th, and 95th percentiles.
        """
    )


# Comparison framework
st.header("Method Comparison")

comparison = [
    {
        "Method": "AHP",
        "Primary Purpose": "Baseline multi-criteria ranking",
        "Main Output": "Criterion weights and project ranking",
    },
    {
        "Method": "AHP-Gaussian",
        "Primary Purpose": "Ranking with Gaussian-adjusted weights",
        "Main Output": "Adjusted criterion weights and project ranking",
    },
    {
        "Method": "Monte Carlo",
        "Primary Purpose": "Evaluate ranking variability under uncertainty",
        "Main Output": "Score distributions and ranking statistics",
    },
]

st.dataframe(
    comparison,
    use_container_width=True,
    hide_index=True,
)


# Simulation assumptions
st.header("Simulation Assumptions")

st.write(
    """
    The Monte Carlo results depend on the uncertainty assumptions
    adopted in the implementation. The simulated distributions
    represent modeled variability based on the available dataset,
    rather than observed future outcomes.

    Consequently, the results should be interpreted as a
    robustness analysis under the specified simulation assumptions,
    not as forecasts of actual project performance.
    """
)


# Limitations
st.header("Limitations")

st.write(
    """
    - Results depend on the selected criteria and their definitions.
    - The ranking reflects the assumptions embedded in each method.
    - Monte Carlo outputs depend on the chosen uncertainty model.
    - Simulated results do not guarantee future project outcomes.
    - The framework supports decision-making but does not replace
      managerial judgment.
    """
)


# Closing statement
st.divider()

st.caption(
    "Project Portfolio Prioritization | "
    "Data Science and Decision Analytics"
)
