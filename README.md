# Machine Learning Branch

Machine learning work from my ML internship.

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

## Day 5 - ML Concepts
Folder: [ML_concepts](ML_concepts)

| Notebook | Topic |
|---|---|
| `01_encoding_methods.ipynb` | Label, one-hot and ordinal encoding |
| `02_overfitting_and_underfitting.ipynb` | Underfitting vs overfitting, cross-validation |
| `03_batch_size_and_epoch.ipynb` | Batches per epoch, effect of batch size and epochs |
| `04_train_test_split.ipynb` | Train, validation and test sets |
| `05_learning_rate.ipynb` | Gradient descent, small vs large learning rate |
| `06_bias_variance_tradeoff.ipynb` | Train vs test error as model complexity grows |
| `07_feature_scaling.ipynb` | Standardization, normalization, effect on KNN |
| `08_model_evaluation.ipynb` | Confusion matrix, accuracy, precision, recall, F1 |

## Day 6 - Model Training and Evaluation
Folder: [model_training_and_evaluation](model_training_and_evaluation)

| Notebook | Topic |
|---|---|
| `01_loss_vs_cost_function.ipynb` | Loss of one row vs average cost |
| `02_mae.ipynb` | Mean Absolute Error |
| `03_mse.ipynb` | Mean Squared Error, effect of big errors |
| `04_rmse.ipynb` | Root Mean Squared Error |
| `05_r2_score.ipynb` | R2 score, good vs bad predictions |
| `06_parameters_vs_hyperparameters.ipynb` | Learned parameters vs chosen hyperparameters, GridSearchCV |
