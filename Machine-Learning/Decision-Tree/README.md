# Decision Tree Classification - Breast Cancer Classification

Breast Cancer Wisconsin Diagnostic Dataset

## Project Overview
This project uses the Breast Cancer Wisconsin Diagnostic dataset to build a machine learning classification model that predicts whether a tumour is Malignant or Benign.

## Dataset
- Dataset: Breast Cancer Wisconsin Diagnostic
- Source: Scikit-learn
- Records: 569
- Features: 30 numerical features
- Target:
  - 0 = Malignant
  - 1 = Benign

## Models Implemented
1. Decision Tree using Gini Impurity
2. Decision Tree using Entropy

## Model Evaluation

| Metric | Gini | Entropy |
|---|---:|---:|
| Accuracy | 94.74% | 96.49% |
| Malignant Recall | 90.70% | 90.70% |

## Hyperparameter Tuning
Tested tree depths from 1 to 10.

- Best test accuracy: 96.49%
- Selected maximum depth: 3
- Deeper trees showed signs of overfitting.

## Cross-Validation
Performed 5-fold cross-validation on the Entropy model.

- Average accuracy: 93.33%
- Standard deviation: 2.18 percentage points

## Concepts Learned
- Decision Tree classification
- Gini Impurity and Entropy
- Information Gain
- Confusion Matrix
- Precision, Recall and F1-score
- ROC-AUC
- Feature Importance
- Hyperparameter Tuning
- Cross-Validation

## Tools and Libraries
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Google Colab

## Disclaimer
This project is for educational purposes only and is not intended for medical diagnosis.
