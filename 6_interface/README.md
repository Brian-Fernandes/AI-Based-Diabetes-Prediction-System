# AI-Based Diabetes Prediction System (Streamlit Interface)

This folder contains the Streamlit-based user interface for the AI-Based Diabetes Prediction System.

## Description
The web application allows users to input patient health details and receive real-time predictions on whether the patient is diabetic or non-diabetic using a trained Random Forest model.

## Technologies Used
- Python
- Streamlit
- NumPy
- Joblib
- Scikit-learn

## How to Run the Application

1. Navigate to the interface folder:
    cd 6_interface

2. Run the Streamlit application:
    python -m streamlit run app.py

3. Open the browser and visit:
    http://localhost:8501


## Input Parameters
- Pregnancies
- Glucose Level
- Blood Pressure
- Skin Thickness
- Insulin Level
- BMI
- Diabetes Pedigree Function
- Age

## Output
- Prediction: Diabetic / Non-Diabetic
- Risk Probability Score

## Note
The trained machine learning model is loaded from the saved `.pkl` file and no retraining occurs inside the application.
