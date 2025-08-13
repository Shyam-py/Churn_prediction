import streamlit as st
import h2o
import pandas as pd

# Start H2O
h2o.init()

# Load the trained model
model_path = "StackedEnsemble_BestOfFamily_1_AutoML_1_20250807_161218"  # Update if needed
model = h2o.load_model(model_path)

# Streamlit App
st.title("📊 Customer Churn Predictor")
st.write("AI-powered churn prediction using H2O AutoML")

# Form for inputs
with st.form("churn_form"):
    gender = st.selectbox("Gender", ["Male", "Female"])
    SeniorCitizen = st.radio("Senior Citizen", [0, 1])
    Partner = st.selectbox("Partner", ["Yes", "No"])
    Dependents = st.selectbox("Dependents", ["Yes", "No"])
    tenure = st.slider("Tenure (Months)", 0, 72, 12)
    PhoneService = st.selectbox("Phone Service", ["Yes", "No"])
    MultipleLines = st.selectbox("Multiple Lines", ["Yes", "No", "No phone service"])
    InternetService = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
    OnlineSecurity = st.selectbox("Online Security", ["Yes", "No", "No internet service"])
    OnlineBackup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"])
    DeviceProtection = st.selectbox("Device Protection", ["Yes", "No", "No internet service"])
    TechSupport = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])
    StreamingTV = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"])
    StreamingMovies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"])
    Contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    PaperlessBilling = st.selectbox("Paperless Billing", ["Yes", "No"])
    PaymentMethod = st.selectbox("Payment Method", [
        "Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"
    ])
    MonthlyCharges = st.number_input("Monthly Charges", min_value=0.0, step=0.1)
    TotalCharges = st.number_input("Total Charges", min_value=0.0, step=0.1)

    submitted = st.form_submit_button("Predict Churn")

# Prediction logic
if submitted:
    try:
        # Create DataFrame
        data = pd.DataFrame([[gender, SeniorCitizen, Partner, Dependents,
                              tenure, PhoneService, MultipleLines, InternetService,
                              OnlineSecurity, OnlineBackup, DeviceProtection,
                              TechSupport, StreamingTV, StreamingMovies, Contract,
                              PaperlessBilling, PaymentMethod, MonthlyCharges, TotalCharges]],
                            columns=['gender', 'SeniorCitizen', 'Partner', 'Dependents',
                                     'tenure', 'PhoneService', 'MultipleLines', 'InternetService',
                                     'OnlineSecurity', 'OnlineBackup', 'DeviceProtection',
                                     'TechSupport', 'StreamingTV', 'StreamingMovies', 'Contract',
                                     'PaperlessBilling', 'PaymentMethod', 'MonthlyCharges', 'TotalCharges'])

        # Convert numeric columns
        numeric_cols = ['SeniorCitizen', 'tenure', 'MonthlyCharges', 'TotalCharges']
        for col in numeric_cols:
            data[col] = pd.to_numeric(data[col], errors='coerce')

        # Convert to H2OFrame
        h2o_data = h2o.H2OFrame(data)

        # Convert strings to categorical
        for col in data.select_dtypes(include='object').columns:
            h2o_data[col] = h2o_data[col].asfactor()

        # Predict
        prediction = model.predict(h2o_data).as_data_frame()
        result = prediction['predict'][0]
        prob = round(prediction['p1'][0] * 100, 2)

        st.success(f"**Prediction:** {'Churn' if result == '1' else 'No Churn'} ({prob}% confidence)")

    except Exception as e:
        st.error(f"⚠️ Error: {str(e)}")