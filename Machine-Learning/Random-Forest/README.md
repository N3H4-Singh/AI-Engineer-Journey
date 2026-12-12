# Credit Card Fraud Detection using Random Forest

## Project Overview

This project focuses on detecting fraudulent credit card transactions using a **Random Forest Classifier**, a supervised machine learning algorithm based on ensemble learning.

The objective is to identify suspicious transactions while minimizing false fraud alerts and, importantly, reducing the number of fraudulent transactions missed by the model.

## Dataset

- **Dataset:** Credit Card Fraud Detection
- **Source:** [Kaggle – Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
- **Total Transactions:** 284,807
- **Legitimate Transactions:** 284,315
- **Fraudulent Transactions:** 492
- **Features:** 30
- **Target Column:** `Class`

Target values:
- `0` – Legitimate transaction
- `1` – Fraudulent transaction

The dataset is highly imbalanced, with fraudulent transactions representing a very small proportion of the total records.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Google Colab

## Machine Learning Workflow

1. **Data Loading:** Imported the credit card transaction dataset using Pandas.
2. **Data Exploration:** Examined dataset dimensions, feature information and target distribution.
3. **Feature and Target Separation:** Separated independent variables (`X`) and the target variable (`y`).
4. **Train-Test Split:** Divided the dataset into 80% training and 20% testing data using stratified sampling.
5. **Model Training:** Trained a Random Forest Classifier with 100 decision trees.
6. **Prediction:** Generated predictions on the unseen test dataset.
7. **Model Evaluation:** Evaluated performance using accuracy, confusion matrix, precision, recall and F1-score.

## Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Number of Estimators | 100 |
| Random State | 42 |
| Parallel Processing | `n_jobs=-1` |
| Training Split | 80% |
| Testing Split | 20% |

## Model Performance

The model achieved the following results on the test dataset:

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 99.942% |
| Fraud Precision | 93.33% |
| Fraud Recall | 71.43% |
| Fraud F1-Score | 80.00% |

### Confusion Matrix

| | Predicted Legitimate | Predicted Fraud |
|---|---:|---:|
| Actual Legitimate | 56,859 | 5 |
| Actual Fraud | 28 | 70 |

### Performance Interpretation

- **True Negatives (56,859):** Legitimate transactions correctly identified.
- **False Positives (5):** Legitimate transactions incorrectly classified as fraudulent.
- **False Negatives (28):** Fraudulent transactions incorrectly classified as legitimate.
- **True Positives (70):** Fraudulent transactions correctly identified.

Although the model achieved 99.942% accuracy, accuracy alone is not sufficient for evaluating fraud detection because of the highly imbalanced dataset.

The fraud recall of 71.43% indicates that the model detected 70 out of 98 fraudulent transactions, while 28 fraudulent transactions were missed.

## Key Learnings

- Understanding ensemble learning and the Random Forest algorithm.
- Understanding Bootstrap Aggregation (Bagging).
- Learning how multiple decision trees contribute to a final prediction.
- Working with highly imbalanced classification datasets.
- Understanding the limitations of accuracy as an evaluation metric.
- Interpreting confusion matrices, precision, recall and F1-score.
- Evaluating machine learning models using unseen test data.

## Conclusion

