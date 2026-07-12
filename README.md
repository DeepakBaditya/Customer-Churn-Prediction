# 📊 Customer Churn Prediction using Machine Learning

> **An end-to-end Machine Learning project that predicts customer churn using a Scikit-learn Pipeline and deploys predictions through an interactive Streamlit dashboard.**

---

## 🚀 Live Demo

🔗 **Streamlit App:** *Coming Soon*

🔗 **GitHub Repository:** *Add your GitHub repository link here*

---

## 📌 Project Overview

Customer churn is one of the biggest challenges for subscription-based businesses. Retaining existing customers is often more cost-effective than acquiring new ones.

This project predicts whether a customer is likely to **churn** or **stay** using machine learning. The complete workflow includes SQL-based data analysis, exploratory data analysis (EDA), feature engineering, model building, evaluation, and deployment with Streamlit.

---

## ✨ Key Features

- 📊 SQL-based data exploration
- 🧹 Data cleaning & preprocessing
- 📈 Exploratory Data Analysis (EDA)
- 🤖 Machine Learning Pipeline
- 🎯 Logistic Regression Classifier
- 📉 Model Evaluation
- 🌐 Interactive Streamlit Dashboard
- 💾 Model saved using Joblib

---

## 📂 Dataset

**Dataset:** IBM Telco Customer Churn Dataset

### Input Features

- Gender
- Senior Citizen
- Partner
- Dependents
- Tenure
- Phone Service
- Internet Service
- Contract Type
- Payment Method
- Monthly Charges
- Total Charges
- Online Services

### Target Variable

```text
Churn
```

---

## 🛠️ Tech Stack

| Category | Technologies |
|-----------|-------------|
| Programming | Python |
| Database | SQLite |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Deployment | Streamlit |
| Model Serialization | Joblib |

---

## 📈 Project Workflow

```text
CSV Dataset
      │
      ▼
SQLite Database
      │
      ▼
SQL Analysis
      │
      ▼
Exploratory Data Analysis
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
Streamlit Dashboard
```

---

# 📊 Exploratory Data Analysis

The analysis revealed several important business insights:

✅ Month-to-Month customers have the highest churn rate.

✅ New customers are more likely to leave than long-term customers.

✅ Customers using Electronic Check tend to churn more frequently.

✅ Higher monthly charges are associated with a greater likelihood of churn.

✅ The dataset is imbalanced, making Precision and Recall important evaluation metrics.

---

# 🤖 Machine Learning Models

### Models Evaluated

- Logistic Regression
- Random Forest Classifier

### Selected Model

✅ Logistic Regression Pipeline

### Why Logistic Regression?

Although Random Forest was tested, Logistic Regression achieved:

- Higher Recall
- Better F1-Score
- Better overall churn detection

making it the preferred model for this business problem.

---

# 📊 Model Performance

| Metric | Value |
|---------|------:|
| Accuracy | **80.03%** |
| Precision | **64%** |
| Recall | **57%** |
| F1 Score | **60%** |

---

# 🖼️ Application Preview

## 📊 Dashboard

![Dashboard](screenshots/dashboard.png)

---

## 🔍 Prediction Result

![Prediction](screenshots/prediction_churn.png)

---

## 📉 Confusion Matrix

![Confusion Matrix](screenshots/confusion_matrix.png)

---

## 📈 Feature Importance

![Feature Importance](screenshots/feature_importance.png)

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/customer-churn-prediction.git
```

Move into the project directory

```bash
cd customer-churn-prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

# 📁 Project Structure

```text
Customer-Churn-Prediction/
│
├── app.py
├── Customer_Churn_Prediction.ipynb
├── churn_pipeline.pkl
├── requirements.txt
├── README.md
├── screenshots/
│   ├── dashboard.png
│   ├── prediction_churn.png
│   ├── confusion_matrix.png
│   └── feature_importance.png
└── .gitignore
```

---

# 💡 Skills Demonstrated

- SQL Queries
- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- Machine Learning
- Scikit-learn Pipeline
- Logistic Regression
- Model Evaluation
- Streamlit Deployment
- Git & GitHub

---

# 🔮 Future Improvements

- Hyperparameter Tuning
- SHAP Explainability
- XGBoost Model
- Cloud Deployment
- Real-Time Database Integration
- Customer Risk Dashboard

---

# 👨‍💻 About Me

**Deepak Baditya**

Aspiring Data Scientist passionate about solving business problems using Machine Learning, SQL, and Python.

- 💼 LinkedIn: *Add your LinkedIn URL*
- 💻 GitHub: *Add your GitHub URL*

---

## ⭐ If you found this project useful, consider giving it a star!
