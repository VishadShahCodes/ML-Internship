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

## Day 7 - Classification Algorithms
Folder: [Classification_concepts](Classification_concepts) (Kaggle diabetes dataset)

| Notebook | Topic |
|---|---|
| `01_dataset_overview.ipynb` | Duplicates, zeros as missing values, class counts |
| `02_knn.ipynb` | KNN, choosing k with cross-validation |
| `03_naive_bayes.ipynb` | Gaussian Naive Bayes, probabilities, spam filter with Multinomial NB |
| `04_logistic_regression.ipynb` | Sigmoid, feature weights, changing the threshold |

## Day 8 - Decision Tree
Folder: [Decision_tree_and_random_forest](Decision_tree_and_random_forest) (Kaggle diabetes dataset)

| Notebook | Topic |
|---|---|
| `01_gini_and_entropy.ipynb` | Gini impurity, entropy, information gain |
| `02_decision_tree.ipynb` | Training, plotting the tree, rules, feature importance |
| `03_tree_tuning.ipynb` | max_depth, min_samples_leaf, pruning, GridSearchCV |

## Day 9 - Random Forest
Folder: [Decision_tree_and_random_forest](Decision_tree_and_random_forest) (Kaggle diabetes and Play Tennis datasets)

| Notebook | Topic |
|---|---|
| `04_random_forest.ipynb` | Bootstrap, tree voting, out-of-bag score, n_estimators |
| `05_tree_regression.ipynb` | Decision tree and random forest regressors |
| `06_comparison.ipynb` | Decision tree vs random forest vs logistic regression |
| `07_play_tennis.ipynb` | Decision tree and random forest on the Play Tennis dataset |

## Day 10 - Regression Algorithms
Folder: [Regression_concepts](Regression_concepts) (Housing price dataset)

| Notebook | Topic |
|---|---|
| `01_linear_regression.ipynb` | Simple and multiple linear regression, weights, MAE, RMSE, R2 |
| `02_ridge_regression.ipynb` | L2 penalty, effect of alpha, GridSearchCV |
| `03_lasso_regression.ipynb` | L1 penalty, features removed by Lasso, GridSearchCV |
| `04_elasticnet.ipynb` | L1 and L2 together, alpha and l1_ratio, GridSearchCV |

## Day 11 - Decision Tree Regression
Folder: [SVM_and_decision_tree_regression](SVM_and_decision_tree_regression) (Housing price dataset)

| Notebook | Topic |
|---|---|
| `04_decision_tree_regression.ipynb` | Splitting by squared error, max_depth, min_samples_leaf, tree rules, feature importance |

## Day 12 - SVM
Folder: [SVM_and_decision_tree_regression](SVM_and_decision_tree_regression) (Kaggle Breast Cancer Wisconsin and Housing price datasets)

| Notebook | Topic |
|---|---|
| `01_svm_classification.ipynb` | Linear SVM, margin, support vectors, effect of C |
| `02_svm_kernels.ipynb` | Linear, RBF, polynomial and sigmoid kernels, gamma, GridSearchCV |
| `03_svm_regression.ipynb` | SVR, epsilon tube, C and epsilon, GridSearchCV |

## Day 13 - Transformers
Folder: [Transformers](Transformers) (small example sentences, no dataset)

| Notebook | Topic |
|---|---|
| `01_tokens_and_embeddings.ipynb` | Tokens, vocabulary, embeddings, positional encoding |
| `02_self_attention.ipynb` | Scores, softmax, attention weights, Query/Key/Value, mask, multi-head attention |
| `03_transformer_block.ipynb` | Attention, add and normalize, feed forward, stacking blocks, word order |

### Transformer basics
A transformer is a neural network that reads all the words of a sentence together and uses attention to find which words are important for each other. It was introduced in the 2017 paper [Attention Is All You Need](https://arxiv.org/abs/1706.03762).

| Term | Meaning |
|---|---|
| Token | A word or a piece of a word |
| Embedding | A list of numbers that represents a token |
| Positional encoding | Tells the model the order of the words |
| Self attention | Each word looks at the other words to understand the context |
| Query, Key, Value | What a word is looking for, what a word offers, the information it gives |
| Multi-head attention | Many attentions running together, each can learn a different relation |
| Feed forward | A small neural network applied to each word after attention |
| Add and normalize | Adds the input back and keeps the numbers stable |
| Mask | Stops a word from looking at the next words |

Attention formula: `Attention(Q, K, V) = softmax(Q x K^T / sqrt(d)) x V`, where `d` is the size of the key vector

| Type | Reads | Used for | Example |
|---|---|---|---|
| Encoder | The full sentence | Understanding text, classification | BERT |
| Decoder | Only the previous words | Generating text | GPT |
| Encoder-decoder | The full input, then generates the output | Translation, summarization | T5 |

### From transformer to LLM
- An LLM (Large Language Model) is a very large transformer trained on a huge amount of text
- Steps: text -> tokens -> embeddings + position -> many transformer blocks -> probability of the next token
- Pretraining: the model learns to predict the next token
- Fine-tuning: the pretrained model is trained further for a specific task or to follow instructions
- Temperature: low gives safer text, high gives more random text
- Context window: the maximum number of tokens the model can read at once
- Hallucination: the model can give a wrong answer confidently

## Day 14 - Hyperparameter Tuning
Folder: [Hyperparameter_tuning](Hyperparameter_tuning) (Random Forest on the Kaggle Breast Cancer Wisconsin dataset)

| Notebook | Topic |
|---|---|
| `01_grid_search_cv.ipynb` | GridSearchCV: tries every combination |
| `02_random_search_cv.ipynb` | RandomizedSearchCV: tries a fixed number of random combinations |
| `03_bayes_search_cv.ipynb` | BayesSearchCV: uses earlier results to choose the next combination (needs `pip install scikit-optimize`) |

## Day 15 - Clustering
Folder: [Clustering](Clustering) (Kaggle Mall Customers dataset)

| Notebook | Topic |
|---|---|
| `01_kmeans.ipynb` | Elbow method, silhouette score, cluster centers, average customer of each cluster |
| `02_hierarchical_clustering.ipynb` | Dendrogram, linkage methods, choosing the number of clusters |
| `03_dbscan.ipynb` | eps, min_samples, noise points, curved groups |

## Day 16 - Cross Validation
Folder: [Cross_validation](Cross_validation) (Kaggle Breast Cancer Wisconsin dataset and a small monthly sales example)

| Notebook | Topic |
|---|---|
| `01_hold_out.ipynb` | Split the data once into train and test, different test sizes |
| `02_k_fold.ipynb` | Split into K parts, each part is the test set once, number of folds |
| `03_stratified_k_fold.ipynb` | K-Fold with the same class balance in every fold |
| `04_leave_one_out.ipynb` | Test on 1 row, train on all the others |
| `05_time_series_split.ipynb` | Train on the past and test on the future, why shuffling is wrong for dates |

## Day 17 - Vectorization
Folder: [Vectorization](Vectorization) (Kaggle SMS Spam Collection dataset)

| Notebook | Topic |
|---|---|
| `01_count_vectorizer.ipynb` | Word counts, stop words, n-grams, spam model |
| `02_tfidf.ipynb` | TF, IDF and TF-IDF step by step, most important words, spam model |
| `03_bert_vectorization.ipynb` | Sentence vectors with a small BERT model, similar messages, spam model (needs `pip install sentence-transformers`) |

## Day 19 - ML Revision
Folder: [ML_revision](ML_revision) (UCI Online Shoppers Purchasing Intention dataset)

| Notebook | Topic |
|---|---|
| `01_eda.ipynb` | Basic EDA: missing values, duplicates, charts, outliers with IQR, purchase rate, page value feature, encoding, findings |
| `02_decision_tree.ipynb` | Decision tree on the cleaned data, best settings with GridSearchCV, confusion matrix |
| `03_random_forest.ipynb` | Random forest on the cleaned data, best settings with GridSearchCV, confusion matrix |
