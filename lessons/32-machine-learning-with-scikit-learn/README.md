# Lesson 32: Machine Learning with Scikit-learn

**Phase:** Phase 4 – Python for AI Engineering

## Learning objectives
- Understand supervised and unsupervised learning.
- Train regression and classification models.
- Evaluate, tune, and package ML pipelines.

## Core concepts

### Learning types
Supervised learning uses labeled examples. Unsupervised learning finds structure without target labels. Reinforcement learning learns through rewards and actions.

### Regression and classification
Regression predicts numeric values; classification predicts categories.

### Lifecycle
Define the problem, prepare features and labels, split data, train, evaluate, tune, and monitor.

### Algorithms
Linear/logistic regression, decision trees, Random Forest, KNN, SVM, and K-Means cover common learning approaches.

### Evaluation
Regression: MAE, MSE, RMSE, R². Classification: accuracy, precision, recall, F1, ROC-AUC, and confusion matrix.

### Preprocessing
Scale numeric features and one-hot encode categorical features. Use pipelines to prevent leakage.

### Tuning
GridSearchCV explores parameter combinations using cross-validation.

## Run the example

```bash
python lesson.py
```

## Practical project

Build a Salesforce-style Customer Churn Prediction model using a labeled dataset, preprocessing pipeline, model comparison, and evaluation.

Starter: `project_starter.py`

## Knowledge check

1. What is the difference between regression and classification?
2. Why split training and test data?
3. What does recall measure?

## Homework

Train and compare at least three models, evaluate them with appropriate metrics, and document limitations and leakage risks.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
