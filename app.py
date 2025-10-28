import streamlit as st
import numpy as np
import pickle

# Streamlit page setup
st.set_page_config(page_title="Customer Churn Prediction", page_icon="📊", layout="centered")
st.title("📊 Customer Churn Prediction App")
st.write("Enter customer details below to predict if they are likely to churn.")

# Load the trained model
try:
    with open("churn_model.pkl", "rb") as file:
        model = pickle.load(file)
except FileNotFoundError:
    st.error("❌ Model file not found! Please ensure 'churn_model.pkl' is in the same folder.")
    st.stop()

# Input fields
credit_score = st.number_input("Credit Score", min_value=300, max_value=1000, value=600)
age = st.number_input("Age", min_value=18, max_value=100, value=35)
tenure = st.number_input("Tenure (years with bank)", min_value=0, max_value=20, value=5)
balance = st.number_input("Account Balance", min_value=0.0, value=50000.0)
num_products = st.number_input("Number of Products", min_value=1, max_value=5, value=1)
has_cr_card = st.selectbox("Has Credit Card?", ("Yes", "No"))
is_active_member = st.selectbox("Is Active Member?", ("Yes", "No"))
estimated_salary = st.number_input("Estimated Salary", min_value=0.0, value=50000.0)

# Convert categorical inputs
has_cr_card = 1 if has_cr_card == "Yes" else 0
is_active_member = 1 if is_active_member == "Yes" else 0

# Predict button
if st.button("🔍 Predict Churn"):
    try:
        input_data = np.array([[credit_score, age, tenure, balance, num_products,
                                has_cr_card, is_active_member, estimated_salary]])
        prediction = model.predict(input_data)[0]

        if prediction == 1:
            st.error("⚠️The customer left the bank (churned).**")
        else:
            st.success("✅ The customer not left the bank (not churn).**")
    except Exception as e:
        st.error(f"Prediction failed: {e}")
