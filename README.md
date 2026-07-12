📊 Customer Churn Prediction using Machine Learning
📌 Project Overview

Customer churn is one of the biggest challenges faced by subscription-based businesses. Losing existing customers is often more expensive than acquiring new ones.

This project builds an end-to-end Machine Learning pipeline that predicts whether a customer is likely to churn based on their demographic information, account details, and subscribed services.

The final solution is deployed as an interactive Streamlit web application, allowing users to enter customer details and receive real-time churn predictions.

🎯 Objectives
Analyze customer churn patterns
Perform exploratory data analysis (EDA)
Build a machine learning model to predict churn
Evaluate model performance using multiple metrics
Deploy the model using Streamlit
📂 Dataset

Dataset:

Telco Customer Churn Dataset

Features include:

Gender
Senior Citizen
Partner
Dependents
Tenure
Internet Service
Contract Type
Payment Method
Monthly Charges
Total Charges

Target Variable

Churn
🛠 Technologies Used
Category Tools
Programming Python
Database SQLite
Data Analysis Pandas, NumPy
Visualization Matplotlib, Seaborn
Machine Learning Scikit-learn
Deployment Streamlit
Model Saving Joblib
📈 Workflow
CSV Dataset
│
▼
SQLite Database
│
▼
SQL Queries
│
▼
EDA
│
▼
Data Cleaning
│
▼
Feature Engineering
│
▼
Machine Learning Pipeline
│
▼
Logistic Regression
│
▼
Model Evaluation
│
▼
Save Pipeline
│
▼
Streamlit Dashboard
🔍 Exploratory Data Analysis

Some important findings:

Month-to-Month customers have the highest churn.
New customers are more likely to churn.
Customers paying through Electronic Check churn more frequently.
Higher monthly charges show a higher tendency toward churn.
The dataset is imbalanced.
🤖 Machine Learning

Models Tested

Logistic Regression
Random Forest Classifier

Final Model

Logistic Regression Pipeline

Reason:

Higher Recall
Better F1 Score
Better overall performance for churn detection
📊 Model Performance
Metric Score
Accuracy 80.03%
Precision 64%
Recall 57%
F1 Score 60%
📷 Screenshots
Dashboard
screenshots/dashboard.png
Prediction
screenshots/prediction_churn.png
Confusion Matrix
screenshots/confusion_matrix.png
Feature Importance
screenshots/feature_importance.png
🚀 How to Run

Clone the repository

git clone YOUR_GITHUB_LINK

Install dependencies

pip install -r requirements.txt

Run

streamlit run app.py
📁 Project Structure
Customer-Churn-Prediction
│
├── app.py
├── Customer_Churn_Prediction.ipynb
├── churn_pipeline.pkl
├── requirements.txt
├── README.md
└── screenshots/
📚 Skills Demonstrated
SQL
Data Cleaning
Exploratory Data Analysis
Feature Engineering
Machine Learning
Pipeline Creation
Logistic Regression
Model Evaluation
Streamlit Deployment
GitHub Project Documentation
Future Improvements
Hyperparameter tuning
XGBoost implementation
SHAP explainability
Cloud deployment
Real-time database integration
