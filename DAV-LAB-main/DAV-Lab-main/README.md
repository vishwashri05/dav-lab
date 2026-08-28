# CS4503: Data Analytics and Visualization — Lab Manual Code

This repository contains the Python code for every experiment in the **CS4503: Data Analytics and Visualization** lab manual (Chennai Institute of Technology). Each experiment from the manual has been saved as a standalone `.py` script inside the `experiments/` folder.

## Requirements

- **Python:** 3.13.2
- **Jupyter Notebook:** 7.3.2
- Libraries: `numpy`, `scipy`, `pandas`, `matplotlib`, `seaborn`, `plotly`, `bokeh`,
  `statsmodels`, `scikit-learn`

Install everything with:

```bash
pip install numpy scipy jupyter statsmodels pandas matplotlib seaborn plotly bokeh scikit-learn
```

> **Note:** Several scripts reference dataset files (e.g. `uci_diabetes (3).csv`,
> `pima_diabetes (3).csv`, `iris_dataset(2d).csv`, `diabetes9.csv`, `data.csv`,
> `data (2c2).xlsx`) that were used locally when the manual was written. Update the file
> paths inside each script to point to your own copies of these datasets before running.

## Experiment Index

| # | File | Category | Description |
|---|------|----------|-------------|
| 1 | `1_installation_and_exploration.py` | Installation and Exploration | Installs and verifies NumPy, SciPy, Jupyter, Statsmodels, Pandas, Matplotlib, Seaborn, Plotly, and Bokeh. |
| 2A | `2A_numpy_operations.py` | Data Handling and Analysis | NumPy array creation, indexing/slicing, element-wise ops, aggregations, boolean masking, fancy indexing, reshaping, structured arrays. |
| 2B | `2B_pandas_dataframe.py` | Data Handling and Analysis | Pandas DataFrame loading, inspection, missing-value handling, filtering, grouping, sorting, exporting. |
| 2C | `2C_reading_data_sources.py` | Data Handling and Analysis | Reading data from CSV (text), Excel, and web-based sources with Pandas. |
| 2D | `2D_iris_descriptive_analytics.py` | Data Handling and Analysis | Descriptive analytics (summary stats, histograms, boxplots, pairplots) on the Iris dataset. |
| 3A | `3A_univariate_analysis.py` | Statistical Analysis — Diabetes Datasets | Univariate stats (mean, median, mode, variance, std dev, skewness, kurtosis) on UCI & Pima diabetes datasets. |
| 3B | `3B_bivariate_regression.py` | Statistical Analysis — Diabetes Datasets | Bivariate analysis via Linear Regression (Glucose vs. BMI) and Logistic Regression (predicting Outcome). |
| 3C | `3C_multiple_regression.py` | Statistical Analysis — Diabetes Datasets | Multiple regression predicting BMI from Glucose, Blood Pressure, and Age. |
| 3D | `3D_comparison_analysis.py` | Statistical Analysis — Diabetes Datasets | Compares univariate, bivariate, and multiple-regression results between the UCI and Pima datasets. |
| 4A | `4A_normal_curves.py` | Data Visualization & Hypothesis Testing | Overlays normal distribution curves on Glucose and BMI histograms. |
| 4B | `4B_ztest.py` | Data Visualization & Hypothesis Testing | Z-test on mean Glucose level against a population mean of 100. |
| 4C | `4C_ttest.py` | Data Visualization & Hypothesis Testing | Independent T-test comparing Glucose, Blood Pressure, and BMI between the two datasets. |
| 4D | `4D_anova.py` | Data Visualization & Hypothesis Testing | One-way ANOVA comparing Glucose, Blood Pressure, and BMI between the two datasets. |
| 5A | `5A_linear_models.py` | Model Building and Validation | Builds/validates Linear Regression models (R², MSE, MAE) predicting Age. |
| 5B | `5B_logistic_models.py` | Model Building and Validation | Builds/validates Logistic Regression models (Accuracy, Precision, Recall, F1, Confusion Matrix) predicting diabetes Outcome. |
| 5C | `5C_time_series_analysis.py` | Model Building and Validation | Time series decomposition, moving average smoothing, and ARIMA forecasting of Glucose levels. |

## Folder Structure

```
dav_lab/
├── README.md
└── experiments/
    ├── 1_installation_and_exploration.py
    ├── 2A_numpy_operations.py
    ├── 2B_pandas_dataframe.py
    ├── 2C_reading_data_sources.py
    ├── 2D_iris_descriptive_analytics.py
    ├── 3A_univariate_analysis.py
    ├── 3B_bivariate_regression.py
    ├── 3C_multiple_regression.py
    ├── 3D_comparison_analysis.py
    ├── 4A_normal_curves.py
    ├── 4B_ztest.py
    ├── 4C_ttest.py
    ├── 4D_anova.py
    ├── 5A_linear_models.py
    ├── 5B_logistic_models.py
    └── 5C_time_series_analysis.py
```

## How to Run

Each script can be run individually, either as a plain Python script or pasted into a Jupyter Notebook cell-by-cell (as originally intended by the manual):

```bash
python experiments/02A_numpy_operations.py
```

or, to work interactively:

```bash
jupyter notebook
# then open a new notebook and paste in the contents of the desired script
```

## Datasets Used

- **UCI Diabetes Dataset** — medical predictor variables and a target variable indicating
  diabetes presence.
- **Pima Indians Diabetes Dataset** — health attributes of Pima Indian women (glucose,
  blood pressure, BMI, etc.) with a diabetes diagnosis label.
- **Iris Dataset** — 150 samples of iris flowers (Setosa, Versicolor, Virginica) with
  sepal/petal length and width features.
- **Google Play Store Apps Dataset** — used for general Pandas DataFrame operations
  (Experiment 2B).

## Notes

- Some scripts (2C, 3A, 3C) load data from placeholder/example paths (e.g. `/mnt/data/...`); replace these with valid local paths before running.
- The `fillna(method=...)` calls from the original manual were updated to `ffill()` / `bfill()` in `02C_reading_data_sources.py` since the `method=` argument is deprecated in current Pandas versions.
- Outputs (plots, printed statistics) will vary depending on the exact dataset samples used, since the manual's datasets appear to be randomly sampled subsets.