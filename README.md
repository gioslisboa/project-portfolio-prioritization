# Project Portfolio Prioritization

## Overview

Organizations often need to prioritize projects when financial, human, and operational resources are limited.

This project develops a data-driven decision-support framework for software project portfolio prioritization using multicriteria decision analysis and stochastic simulation.

Three complementary approaches are implemented:

- **Analytic Hierarchy Process (AHP)**
- **AHP-Gaussian**
- **Monte Carlo Simulation**

The project combines deterministic ranking methods and stochastic analysis to evaluate project priorities, incorporate criterion variability, and assess ranking robustness under uncertainty.

## Objective

The objective is to develop and evaluate a structured approach for prioritizing projects based on multiple evaluation criteria.

The analysis aims to:

- Define the relative importance of project evaluation criteria.
- Rank projects using conventional AHP.
- Incorporate criterion variability through the AHP-Gaussian approach.
- Use Monte Carlo simulation to evaluate score and ranking uncertainty.
- Compare the rankings produced by the different approaches.
- Identify projects that remain highly ranked across deterministic and simulation-based analyses.

## Dataset

The project uses a dataset containing 4,000 software projects and 51 variables.

Six criteria are selected for the prioritization analysis:

| Criterion | Objective |
|---|---|
| Project Budget | Minimize |
| Estimated Timeline | Minimize |
| Complexity Score | Minimize |
| Previous Delivery Success Rate | Maximize |
| Resource Availability | Maximize |
| Historical Risk Incidents | Minimize |

The dataset supports exploratory analysis, AHP prioritization, Monte Carlo simulation, and AHP-Gaussian analysis.

## Methodology

### 1. Exploratory Data Analysis

The dataset is analyzed to understand its structure, data quality, distributions, and relationships between the selected evaluation criteria.

The analysis includes:

- Dataset structure and data types
- Missing-value analysis
- Duplicate analysis
- Descriptive statistics
- Criterion distributions
- Correlation analysis

### 2. Analytic Hierarchy Process (AHP)

AHP is used to determine the relative importance of evaluation criteria through pairwise comparisons.

The resulting criteria weights are applied to the normalized project data to calculate an overall score and ranking for each project.

The consistency of the pairwise comparison matrix is evaluated using the Consistency Ratio.

### 3. Monte Carlo Simulation

Monte Carlo simulation evaluates the uncertainty associated with project scores and rankings.

Criterion values are simulated using an empirical uncertainty model based on the observed variability of the portfolio.

The simulation generates distributions of possible scores and rankings, allowing the analysis to estimate:

- Mean score
- Standard deviation
- Minimum and maximum simulated scores
- 5th percentile
- Median
- 95th percentile

The simulation results are compared with the deterministic AHP ranking.

The simulation is used to assess uncertainty and ranking robustness, not to forecast future project outcomes.

### 4. AHP-Gaussian

The AHP-Gaussian approach incorporates criterion variability through a Gaussian adjustment to the weighting process.

The adjusted weights combine:

- The relative importance defined by AHP
- The coefficient of variation of each criterion

The resulting weights are applied to the normalized decision matrix to generate an AHP-Gaussian ranking.

The results are compared with conventional AHP and Monte Carlo rankings.

## Results

The analyses show a high degree of consistency between conventional AHP and Monte Carlo rankings.

The Spearman correlation between these rankings is approximately **0.996**.

The Top-20 comparison identifies projects whose prioritization is more sensitive to the treatment of uncertainty.

The AHP-Gaussian analysis provides an additional perspective by incorporating criterion variability into the weighting process.

Together, these methods provide complementary information for evaluating project portfolio priorities and ranking robustness.

## Streamlit Application

The project includes an interactive Streamlit application with four pages:

| Page | Description |
|---|---|
| Executive Overview | Portfolio indicators and main prioritization results |
| Ranking Analysis | Comparison between AHP and Monte Carlo rankings |
| Sensitivity Analysis | Analysis of ranking variability and uncertainty |
| Methodology | Description of the methods, assumptions, and limitations |

## Technologies

- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- Streamlit

## Project Structure

```text
project-portfolio-prioritization/
│
├── app/
│   ├── 01_Executive_Overview.py
│   └── pages/
│       ├── 02_Ranking_Analysis.py
│       ├── 03_Sensitivity_Analysis.py
│       └── 04_Methodology.py
│
├── data/
│   ├── raw/
│   │   └── projects.csv
│   └── processed/
│       ├── ahp_ranking.csv
│       ├── monte_carlo_ranking.csv
│       ├── ahp_monte_carlo_comparison.csv
│       ├── ahp_gaussian_ranking.csv
│       ├── ahp_gaussian_weights.csv
│       └── ahp_gaussian_monte_carlo_comparison.csv
│
├── notebooks/
│   ├── 01_data_ingestion.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   ├── 03_ahp.ipynb
│   ├── 04_monte_carlo_simulation.ipynb
│   └── 05_ahp_gaussian.ipynb
│
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   └── ahp.py
│
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/gioslisboa/project-portfolio-prioritization.git

cd project-portfolio-prioritization
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
python -m streamlit run app/01_Executive_Overview.py
```

The application will be available at:

```text
http://localhost:8501
```

### 5. Run the notebooks

The notebooks can be executed in the following order:

1. `01_data_ingestion.ipynb`
2. `02_exploratory_data_analysis.ipynb`
3. `03_ahp.ipynb`
4. `04_monte_carlo_simulation.ipynb`
5. `05_ahp_gaussian.ipynb`

The notebooks generate processed datasets stored in `data/processed/`, which are reused by subsequent analyses and the Streamlit application.

## Limitations

The results should be interpreted as decision-support information rather than as an automatic project selection mechanism.

The Monte Carlo uncertainty model is based on assumptions derived from observed portfolio variability and therefore does not represent a direct forecast of future project outcomes.

The AHP-Gaussian implementation represents the specific Gaussian adjustment adopted for this analysis. Alternative formulations may use different approaches to incorporate variability into the weighting process.

Additional business constraints, strategic priorities, resource limitations, project dependencies, and managerial judgment should be considered before making final portfolio decisions.

## Roadmap

- [x] Project structure
- [x] Data ingestion
- [x] Exploratory Data Analysis
- [x] Data preprocessing
- [x] AHP implementation
- [x] Monte Carlo simulation
- [x] AHP-Gaussian analysis
- [x] Ranking comparison
- [x] Uncertainty analysis
- [x] Streamlit application foundation
- [ ] Refactor reusable analysis components into `src/`
- [ ] Add automated tests
- [ ] Improve application visualizations and user experience
- [ ] Expand project documentation