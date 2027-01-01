# ML Internship

My ML internship journey, from Python and data analysis basics
to training and evaluating real machine learning models.

**Tools:** Git, Python, pandas, scikit-learn, PyTorch

## Branches
| Branch | Contents |
|---|---|
| `main` | This README |
| `python` | Python practice code and Git notes |
| `machine-learning` | Machine learning work |

## Daily Log

**Day 1 - 7 Dec 2026**
- Git: repository, commit, push, pull, clone, restore
- Python: variables, operators, conditionals, loops, data structures, functions, error and file handling
- Code: [day1_python_basics](https://github.com/VishadShahCodes/ML-Internship/tree/python/day1_python_basics)

**Day 2 - 8 Dec 2026**
- Git: branches, switch, stash, branch naming, commit messages
- Python: OOP (class, constructor, inheritance, encapsulation, polymorphism, abstraction), exception and file handling
- Code: [day2_python_oop](https://github.com/VishadShahCodes/ML-Internship/tree/python/day2_python_oop), notes: [GIT_COMMANDS.md](https://github.com/VishadShahCodes/ML-Internship/blob/python/GIT_COMMANDS.md)

**Day 3 - 9 Dec 2026**
- Concepts: mean, median, mode, variance, std; AI vs ML vs DL, computer vision, transformers; types of data; ML life cycle
- Data: overview of the Kaggle Superstore dataset (data types, statistics, charts, key findings)
- Code: [superstore_overview.ipynb](https://github.com/VishadShahCodes/ML-Internship/blob/machine-learning/Superstore/superstore_overview.ipynb)

**Day 4 - 10 Dec 2026**
- EDA: dataset structure, outliers, imbalanced classes, unnecessary columns, feature engineering, missing values and duplicates
- Time-series: trends, seasonality, correlations, skewness, autocorrelation, time-based split
- Code: [EDA_time_series](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/EDA_time_series)

**Day 5 - 11 Dec 2026**
- ML concepts: encoding, overfitting and underfitting, batch size and epoch, train-validation-test split, learning rate
- Bias-variance trade-off, feature scaling, model evaluation with confusion matrix, precision, recall and F1
- Code: [ML_concepts](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/ML_concepts)

**Day 6 - 14 Dec 2026**
- Regression metrics: loss vs cost function, MAE, MSE, RMSE, R2 score
- Model parameters vs hyperparameters, tuning with GridSearchCV
- Code: [model_training_and_evaluation](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/model_training_and_evaluation)

**Day 7 - 15 Dec 2026**
- Classification: KNN, Naive Bayes (Gaussian and Multinomial), Logistic Regression on the Kaggle diabetes dataset
- Choosing k with cross-validation, sigmoid and threshold, when to use which algorithm
- Code: [Classification_concepts](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/Classification_concepts)

**Day 8 - 16 Dec 2026**
- Decision tree: Gini, entropy, information gain, plotting the tree, feature importance
- Overfitting in trees, pruning, tuning with max_depth, min_samples_leaf and GridSearchCV
- Code: [Decision_tree_and_random_forest](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/Decision_tree_and_random_forest) (notebooks 01-03)

**Day 9 - 17 Dec 2026**
- Random forest: bootstrap, bagging, tree voting, out-of-bag score, regression with trees, comparison with logistic regression
- Practice on a new Kaggle dataset (Play Tennis): missing values, one-hot encoding, information gain, decision tree vs random forest
- Code: [Decision_tree_and_random_forest](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/Decision_tree_and_random_forest) (notebooks 04-07)

**Day 10 - 18 Dec 2026**
- Regression: simple and multiple linear regression, Ridge (L2), Lasso (L1) and ElasticNet on a housing price dataset
- Feature scaling, effect of alpha and l1_ratio on the weights, tuning with GridSearchCV, MAE, RMSE and R2
- Code: [Regression_concepts](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/Regression_concepts)

**Day 11 - 21 Dec 2026**
- Decision tree regression on the Housing price dataset: splitting by squared error, each leaf predicts the average price
- Overfitting of an unlimited tree, tuning max_depth and min_samples_leaf with GridSearchCV, tree rules and feature importance
- Code: [SVM_and_decision_tree_regression](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/SVM_and_decision_tree_regression)

**Day 12 - 22 Dec 2026**
- SVM classification on the Kaggle Breast Cancer dataset: margin, support vectors, effect of C, kernels (linear, RBF, polynomial, sigmoid) and gamma, best kernel RBF with 97.4% test accuracy
- SVM regression (SVR) on the Housing price dataset: epsilon tube, tuning C, epsilon and gamma with GridSearchCV
- Code: [SVM_and_decision_tree_regression](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/SVM_and_decision_tree_regression)

**Day 13 - 23 Dec 2026**
- Transformers: tokens, embeddings, positional encoding, self attention (Query, Key, Value), multi-head attention and the transformer block in PyTorch
- LLM basics: encoder vs decoder (BERT vs GPT), pretraining, fine-tuning, next token prediction, temperature and context window
- Code: [Transformers](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/Transformers)

**Day 14 - 24 Dec 2026**
- Hyperparameter tuning of a Random Forest on the Kaggle Breast Cancer dataset: GridSearchCV, RandomizedSearchCV and BayesSearchCV (scikit-optimize)
- Tuned n_estimators, max_depth and min_samples_leaf with 5-fold cross validation, checked the best model on the test data
- Code: [Hyperparameter_tuning](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/Hyperparameter_tuning)

**Day 15 - 28 Dec 2026**
- Clustering (unsupervised learning) on the Kaggle Mall Customers dataset: K-Means with elbow method and silhouette score, hierarchical clustering with dendrogram
- DBSCAN: eps, min_samples and noise points, curved groups that K-Means cannot separate
- Code: [Clustering](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/Clustering)

**Day 16 - 29 Dec 2026**
- Cross validation: Hold Out, K-Fold, Stratified K-Fold and Leave One Out with an SVM on the Kaggle Breast Cancer dataset
- Time Series Split on a monthly sales example: train on the past, test on the future, and why shuffling gives a score that is too good
- Code: [Cross_validation](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/Cross_validation)

**Day 17 - 29 Dec 2026**
- Vectorization (text to numbers) on the Kaggle SMS Spam Collection dataset: Count Vectorizer with stop words and n-grams, TF-IDF worked out step by step
- BERT sentence vectors: finding messages with a similar meaning, and a spam / not spam model with each method
- Code: [Vectorization](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/Vectorization)

**Day 18 - 30 Dec 2026**
- Asyncio: `async`, `await` and `asyncio.gather()` in a small breakfast example, tea (3 seconds) and toast (2 seconds) made together in 3 seconds
- Logging to the screen and a file, in a proper folder structure
- Code: [day18_async_logging](https://github.com/VishadShahCodes/ML-Internship/tree/python/day18_async_logging)

**Day 19 - 31 Dec 2026**
- ML revision: basic EDA on the Online Shoppers Purchasing Intention dataset, with column types, missing values, duplicates and summary
- Simple charts: count plots and box plot, and outliers with the IQR method
- Compared buyers and non-buyers, purchase rate by month, visitor type and weekend
- New feature HasPageValue: 56.3% bought with a page value and 3.9% without
- One-hot encoding of Month and VisitorType, True and False to 1 and 0
- Decision tree and random forest to predict if a visitor will buy, best settings found with GridSearchCV
- Code: [ML_revision](https://github.com/VishadShahCodes/ML-Internship/tree/machine-learning/ML_revision)

**Day 20 - 01 Jan 2027**
- Python and database revision: connecting to SQLite, creating a table, inserting and reading rows
- ORM with SQLAlchemy: a `Student` class instead of SQL to add, read, update and delete
- Migrations with Alembic: create the table, add an email column, upgrade and downgrade
- Why manual SQL is risky in production, with an SQL injection example and the safe query
- Code: [day20_database](https://github.com/VishadShahCodes/ML-Internship/tree/python/day20_database)
