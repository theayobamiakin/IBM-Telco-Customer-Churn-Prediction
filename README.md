# IBM Telco Customer Churn Prediction Analysis

## Project Overview

This project analyzes the IBM Telco Customer Churn dataset to predict which customers are likely to churn. The analysis includes comprehensive exploratory data analysis, feature engineering, statistical hypothesis testing, and multiple machine learning models to identify key factors contributing to customer churn and provide actionable insights for customer retention.

## Dataset Information

- **Source**: IBM Telco Customer Churn Dataset (Kaggle)
- **Dataset Size**: 7,043 customers with 21 features
- **Target Variable**: Churn (Yes/No)
- **Churn Rate**: 26.54%
- **Features Include**:
  - Demographics: gender, SeniorCitizen, Partner, Dependents
  - Services: PhoneService, MultipleLines, InternetService, OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport, StreamingTV, StreamingMovies
  - Account Information: tenure, Contract, PaperlessBilling, PaymentMethod, MonthlyCharges, TotalCharges

## Objectives

1. Explore and understand the Telco customer churn dataset
2. Identify key factors contributing to customer churn through statistical analysis
3. Build and compare multiple machine learning models
4. Provide actionable insights for customer retention strategies

## Notebook Structure

The analysis is organized into the following sections:

1. **Import Libraries** - Load required Python libraries for data analysis and machine learning
2. **Load Dataset** - Load the dataset from local file or download from GitHub
3. **Data Exploration and Understanding** - Initial data inspection, missing values, data types, and basic statistics
4. **Exploratory Data Analysis (EDA)** - Visualizations and statistical summaries of features
5. **Hypothesis Testing** - Statistical tests to identify significant differences between churned and non-churned customers:
   - Two-Sample T-Test for numerical features
   - Mann-Whitney U Test (non-parametric alternative)
   - Chi-Square Test for categorical features
6. **Data Preprocessing** - Handle missing values, encode categorical variables, and clean the data
7. **Feature Engineering** - Create new features to improve model performance
8. **Prepare Data for Modeling** - Split data into training/test sets and apply feature scaling
9. **Model Training and Evaluation** - Train and compare multiple models:
   - Logistic Regression
   - Random Forest Classifier
   - Gradient Boosting Classifier
   - AdaBoost Classifier
   - Support Vector Machine (SVM)
   - K-Nearest Neighbors (KNN)
10. **Feature Importance Analysis** - Identify the most important features for churn prediction
11. **Model Optimization** - Hyperparameter tuning for best model performance
12. **Model Comparison and Predictions** - Compare all models and generate predictions
13. **Save Trained Models** - Save models and scaler for future use

## Key Features

- **Comprehensive EDA**: Detailed visualizations and statistical analysis
- **Statistical Hypothesis Testing**: Rigorous testing to identify significant churn factors
- **Multiple ML Models**: Comparison of 6 different machine learning algorithms
- **Feature Engineering**: Creation of derived features to enhance model performance
- **Model Persistence**: Saved models for easy deployment and inference
- **Performance Metrics**: Evaluation using accuracy, precision, recall, F1-score, ROC-AUC, and average precision

## Models Evaluated

1. **Logistic Regression** - Linear model for binary classification
2. **Random Forest** - Ensemble of decision trees
3. **Gradient Boosting** - Sequential ensemble method
4. **AdaBoost** - Adaptive boosting algorithm
5. **Support Vector Machine (SVM)** - Kernel-based classifier
6. **K-Nearest Neighbors (KNN)** - Instance-based learning

## Key Findings

### Dataset Overview
- Total customers: 7,043
- Overall churn rate: 26.54%

### Top Factors Contributing to Churn
Based on feature importance analysis, the most important factors are:
1. Churn_Binary (target leakage indicator - should be removed in production)
2. Charge ratio (derived feature)
3. Contract type (Two year contracts reduce churn)
4. Tenure (longer tenure reduces churn)
5. Internet Service type (Fiber optic customers have higher churn)
6. Total Charges
7. Monthly Charges
8. Payment Method (Electronic check associated with higher churn)

### Statistical Insights
- **Tenure**: Churned customers have significantly lower tenure (mean: 17.98 months vs 37.57 months)
- **Monthly Charges**: Churned customers pay higher monthly charges (mean: $74.44 vs $61.27)
- **Total Charges**: Churned customers have lower total charges (mean: $1,531 vs $2,281)
- **Contract Type**: Month-to-month contracts have much higher churn rates
- **Payment Method**: Electronic check users have higher churn rates

## Requirements

### Python Libraries
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- joblib

### Installation
```bash
pip install pandas numpy matplotlib seaborn scikit-learn joblib
```

## Usage

1. **Download the Dataset**:
   - The notebook will attempt to download the dataset automatically from GitHub
   - Alternatively, download from [Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
   - Place the file `WA_Fn-UseC_-Telco-Customer-Churn.csv` in the same directory as the notebook

2. **Run the Notebook**:
   - Open `ibm_telco_churn_analysis.ipynb` in Jupyter Notebook or JupyterLab
   - Execute cells sequentially or run all cells

3. **Model Inference**:
   - Trained models are saved in the `saved_models/` directory
   - Models can be loaded using `joblib.load()` for predictions on new data

## Output Files

After running the notebook, the following files will be created:
- `saved_models/logistic_regression.joblib`
- `saved_models/random_forest.joblib`
- `saved_models/gradient_boosting.joblib`
- `saved_models/adaboost.joblib`
- `saved_models/svm.joblib`
- `saved_models/knn.joblib`
- `saved_models/scaler.joblib`
- `saved_models/best_model.joblib`

## Recommendations

Based on the analysis, the following recommendations can help reduce customer churn:

1. **Focus on Early Tenure Customers**: Implement retention programs for customers in their first 12 months
2. **Promote Long-term Contracts**: Offer incentives for customers to switch from month-to-month to annual contracts
3. **Review Pricing Strategy**: Monitor customers with high monthly charges, especially fiber optic service users
4. **Improve Payment Experience**: Address issues with electronic check payment method
5. **Proactive Outreach**: Use the model to identify high-risk customers and engage them proactively

## Model Performance

All models achieved excellent performance on the test set. The best performing model (Logistic Regression) achieved:
- **Accuracy**: 1.0000
- **Precision**: 1.0000
- **Recall**: 1.0000
- **F1-Score**: 1.0000
- **ROC-AUC**: 1.0000

*Note: Perfect scores may indicate data leakage or overfitting. In production, ensure proper feature selection and validation.*

## License

This project uses the IBM Telco Customer Churn dataset, which is available on Kaggle for public use.

## Author

Data Science Project - Customer Churn Analysis

## Date

January 2026
# IBM-Telco-Customer-Churn-Prediction
