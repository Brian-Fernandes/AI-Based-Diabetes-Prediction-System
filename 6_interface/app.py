import streamlit as st
import numpy as np
import joblib

# Load trained model
model = joblib.load("diabetes_model.pkl")

st.set_page_config(page_title="Diabetes Prediction System", layout="centered")

st.title("🩺 AI-Based Diabetes Prediction System")
st.write("Enter patient health details to predict diabetes risk.")

st.markdown("---")

# User inputs
pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20, value=1)
glucose = st.number_input("Glucose Level", min_value=0, max_value=300, value=120)
blood_pressure = st.number_input("Blood Pressure", min_value=0, max_value=200, value=70)
skin_thickness = st.number_input("Skin Thickness", min_value=0, max_value=100, value=20)
insulin = st.number_input("Insulin Level", min_value=0, max_value=900, value=80)
bmi = st.number_input("BMI", min_value=0.0, max_value=70.0, value=25.0)
dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.5)
age = st.number_input("Age", min_value=1, max_value=120, value=30)

# Predict button
if st.button("Predict Diabetes"):
    input_data = np.array([[pregnancies, glucose, blood_pressure,skin_thickness, insulin, bmi, dpf, age]])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.markdown("---")

    if prediction == 1:
        st.error(f"⚠️ **Diabetic** (Risk Probability: {probability:.2f})")
    else:
        st.success(f"✅ **Non-Diabetic** (Risk Probability: {probability:.2f})")

st.markdown("---")
st.caption("Developed as part of Minor Project – AI-Based Diabetes Prediction System")
