import streamlit as st
import pandas as pd
import joblib

model = joblib.load("depression_model.pkl")

st.title("🧠 Student Depression Prediction")

gender = st.selectbox("Gender", ["Male", "Female"])
age = st.number_input("Age", 10, 60, 21)
city = st.selectbox("City", ["Other", "Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata"])
degree = st.selectbox("Degree", ["B.Tech", "BSc", "BA", "B.Com", "MSc", "Other"])

academic_pressure = st.slider("Academic Pressure", 0, 5, 5)
work_pressure = st.slider("Work Pressure", 0, 5, 0)
cgpa = st.number_input("CGPA", 0.0, 10.0, 7.5)
study_satisfaction = st.slider("Study Satisfaction", 0, 5, 0)
job_satisfaction = st.slider("Job Satisfaction", 0, 5, 0)

sleep_duration = st.selectbox("Sleep Duration", ["Less than 5 hours", "5-6 hours", "7-8 hours", "More than 8 hours"])
dietary_habits = st.selectbox("Dietary Habits", ["Healthy", "Moderate", "Unhealthy"])
suicidal = st.selectbox("Have you ever had suicidal thoughts ?", ["Yes", "No"])
work_study_hours = st.number_input("Work/Study Hours", 0, 24, 8)
financial_stress = st.slider("Financial Stress", 0, 5, 3)
family_history = st.selectbox("Family History of Mental Illness", ["Yes", "No"])

# Manual encoding
data = pd.DataFrame({
    "Gender": [1 if gender == "Male" else 0],
    "Age": [age],
    "City": [0],
    "Profession": [0],
    "Academic Pressure": [academic_pressure],
    "Work Pressure": [work_pressure],
    "CGPA": [cgpa],
    "Study Satisfaction": [study_satisfaction],
    "Job Satisfaction": [job_satisfaction],
    "Sleep Duration": [0 if sleep_duration == "Less than 5 hours" else 1 if sleep_duration == "5-6 hours" else 2 if sleep_duration == "7-8 hours" else 3],
    "Dietary Habits": [0 if dietary_habits == "Healthy" else 1 if dietary_habits == "Moderate" else 2],
    "Degree": [0],
    "Have you ever had suicidal thoughts ?": [1 if suicidal == "Yes" else 0],
    "Work/Study Hours": [work_study_hours],
    "Financial Stress": [financial_stress],
    "Family History of Mental Illness": [1 if family_history == "Yes" else 0],
})

# Match model column order
data = data[model.feature_names_in_]

st.write("### Input Data")
st.write(data)

if st.button("Predict"):
    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("⚠️ Depression Risk Detected")
    else:
        st.success("✅ No Depression Risk Detected")