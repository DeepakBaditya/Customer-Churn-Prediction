import streamlit as st
import pandas as pd
import joblib

# ==========================================================
# Load Trained Pipeline
# ==========================================================

model = joblib.load("churn_pipeline.pkl")

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# ==========================================================
# Sidebar
# ==========================================================

st.sidebar.title("📊 Customer Churn Prediction")

st.sidebar.info(
"""
This application predicts whether a telecom customer is likely to churn.

### Machine Learning Model
- Logistic Regression
- Scikit-learn Pipeline
- OneHotEncoder
- Joblib

### Dataset
IBM Telco Customer Churn Dataset
"""
)

st.sidebar.success("Developed using Python, Scikit-learn and Streamlit")

# ==========================================================
# Main Title
# ==========================================================

st.title("📊 Customer Churn Prediction Dashboard")

st.markdown("""
Predict whether a customer is likely to **Churn** or **Stay**
using a trained Machine Learning Pipeline.
""")

st.divider()

# ==========================================================
# Input Section
# ==========================================================

st.subheader("📝 Customer Information")

col1, col2 = st.columns(2)

# ---------------- LEFT COLUMN ---------------- #

with col1:

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    SeniorCitizen = st.selectbox(
        "Senior Citizen",
        [0, 1],
        format_func=lambda x: "Yes" if x == 1 else "No"
    )

    Partner = st.selectbox(
        "Partner",
        ["Yes", "No"]
    )

    Dependents = st.selectbox(
        "Dependents",
        ["Yes", "No"]
    )

    tenure = st.slider(
        "Tenure (Months)",
        0,
        72,
        12
    )

    PhoneService = st.selectbox(
        "Phone Service",
        ["Yes", "No"]
    )

    MultipleLines = st.selectbox(
        "Multiple Lines",
        ["No", "Yes", "No phone service"]
    )

    InternetService = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )

# ---------------- RIGHT COLUMN ---------------- #

with col2:

    OnlineSecurity = st.selectbox(
        "Online Security",
        ["Yes", "No", "No internet service"]
    )

    OnlineBackup = st.selectbox(
        "Online Backup",
        ["Yes", "No", "No internet service"]
    )

    DeviceProtection = st.selectbox(
        "Device Protection",
        ["Yes", "No", "No internet service"]
    )

    TechSupport = st.selectbox(
        "Tech Support",
        ["Yes", "No", "No internet service"]
    )

    StreamingTV = st.selectbox(
        "Streaming TV",
        ["Yes", "No", "No internet service"]
    )

    StreamingMovies = st.selectbox(
        "Streaming Movies",
        ["Yes", "No", "No internet service"]
    )

    Contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )

    PaperlessBilling = st.selectbox(
        "Paperless Billing",
        ["Yes", "No"]
    )

    PaymentMethod = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

    MonthlyCharges = st.number_input(
        "Monthly Charges ($)",
        min_value=0.0,
        max_value=200.0,
        value=70.0
    )

    TotalCharges = st.number_input(
        "Total Charges ($)",
        min_value=0.0,
        max_value=10000.0,
        value=1000.0
    )

st.divider()

# ==========================================================
# Prediction
# ==========================================================

if st.button("🔍 Predict Churn", use_container_width=True):

    customer = pd.DataFrame({

        "gender": [gender],
        "SeniorCitizen": [SeniorCitizen],
        "Partner": [Partner],
        "Dependents": [Dependents],
        "tenure": [tenure],
        "PhoneService": [PhoneService],
        "MultipleLines": [MultipleLines],
        "InternetService": [InternetService],
        "OnlineSecurity": [OnlineSecurity],
        "OnlineBackup": [OnlineBackup],
        "DeviceProtection": [DeviceProtection],
        "TechSupport": [TechSupport],
        "StreamingTV": [StreamingTV],
        "StreamingMovies": [StreamingMovies],
        "Contract": [Contract],
        "PaperlessBilling": [PaperlessBilling],
        "PaymentMethod": [PaymentMethod],
        "MonthlyCharges": [MonthlyCharges],
        "TotalCharges": [TotalCharges]

    })

    prediction = model.predict(customer)[0]
    probability = model.predict_proba(customer)[0]

    churn_probability = probability[1] * 100
    stay_probability = probability[0] * 100

    st.divider()

    st.subheader("📋 Customer Summary")

    st.dataframe(customer, use_container_width=True)

    st.divider()

    st.subheader("📈 Prediction Result")

    if prediction == "Yes":

        st.error("⚠️ The customer is likely to CHURN.")

    else:

        st.success("✅ The customer is likely to STAY.")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            label="Probability of Staying",
            value=f"{stay_probability:.2f}%"
        )

    with col2:

        st.metric(
            label="Probability of Churning",
            value=f"{churn_probability:.2f}%"
        )

    st.write("### 📊 Churn Risk")

    st.progress(churn_probability / 100)

    if churn_probability >= 70:

        st.error("🔴 High Risk Customer")

    elif churn_probability >= 40:

        st.warning("🟠 Medium Risk Customer")

    else:

        st.success("🟢 Low Risk Customer")

st.divider()

with st.expander("📘 About this Project"):

    st.markdown("""
### Customer Churn Prediction

This project predicts whether a telecom customer is likely to churn using a
Machine Learning Pipeline built with Scikit-learn.

### Workflow

- Data Collection
- SQL Analysis
- Exploratory Data Analysis
- Data Cleaning
- Feature Engineering
- Pipeline Creation
- Logistic Regression
- Streamlit Deployment

### Technologies Used

- Python
- Pandas
- NumPy
- SQLite
- Scikit-learn
- Streamlit
- Joblib

### Model Performance

- Accuracy: **80%**
- Precision: **64%**
- Recall: **57%**
- F1 Score: **60%**
""")

st.divider()

st.caption(
    "Developed by Deepak Baditya | GitHub: https://github.com/DeepakBaditya"
)