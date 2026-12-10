# Machine Learning Branch

Machine learning work from my ML internship.

## Dataset
Datasets are not uploaded to GitHub (they are in `.gitignore`).
To run the notebooks, download the [Superstore dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) from Kaggle and save it as `Superstore/Sample - Superstore.csv`.

## Day 3 - Superstore Dataset Overview
Folder: [Superstore](Superstore)

| File | What it is |
|---|---|
| `superstore_overview.ipynb` | Overview notebook (9,994 orders, 21 columns) |

What the notebook covers:
- Size, columns, data types, missing values
- Types of data: continuous, discrete, categorical, text, time-series
- Mean, median, mode, variance and standard deviation
- Sales and profit by category, region and sub-category
- Charts and key findings

## Day 4 - Exploratory Data Analysis (Time-Series)
Folder: [EDA_time_series](EDA_time_series) (uses the Superstore dataset)

| Notebook | Topic |
|---|---|
| `01_dataset_structure.ipynb` | Understanding the dataset and its structure |
| `02_visualization_and_outliers.ipynb` | Visualizing data, outliers (box plot, IQR, Z-score) |
| `03_balanced_vs_imbalanced_classes.ipynb` | Balanced vs imbalanced classes, oversampling, undersampling, stratified split |
| `04_unnecessary_columns.ipynb` | Constant, ID and repeated columns |
| `05_feature_engineering.ipynb` | Date, shipping, price, discount level and previous month features, one-hot encoding |
| `06_missing_values_and_duplicates.ipynb` | Missing values, filling methods, duplicates |
| `07_trends_and_seasonality.ipynb` | Trend, seasonality, decomposition |
| `08_correlations.ipynb` | Pearson and Spearman correlation, relationships |
| `09_extra_eda_concepts.ipynb` | Skewness, log transform, pair plot, autocorrelation, time-based split, scaling |
