# -*- coding: utf-8 -*-
"""
Created on Tue Dec 23 01:54:54 2025

@author: Admin
"""

import streamlit as st
import pandas as pd
import joblib

# ================== Page Config ==================
st.set_page_config(page_title="Student SDK Major Prediction", page_icon="🎯", layout="wide")
st.title("🎓 Student SDK Major Prediction")

# ================== Load model and encoders ==================
model = joblib.load("model.pkl")
le_sdkmajer = joblib.load("le_sdkmajer.pkl")
le_major = joblib.load("le_major.pkl")
le_gender = joblib.load("le_gender.pkl")
le_desired_field = joblib.load("le_desired_field.pkl")

# ================== Sidebar: Student Information ==================
st.sidebar.header("Student Information")
age = st.sidebar.number_input("Age", min_value=0, max_value=100, value=18, step=1)
gender = st.sidebar.selectbox("Gender", le_gender.classes_)
student_major_input = st.sidebar.selectbox("Student Major", le_major.classes_)

# ================== Skills Section ==================
st.header("Cognitive Skills & Test Info")
cols1, cols2 = st.columns(2)

with cols1:
    logical = st.number_input("Logical Reasoning", min_value=0.0, max_value=16.5, value=0.0, step=0.5)
    memory = st.number_input("Memory & Recall", min_value=0.0, max_value=5.0, value=0.0, step=0.5)
    problem = st.number_input("Problem Solving", min_value=0.0, max_value=15.0, value=0.0, step=0.5)
    analytical = st.number_input("Analytical Thinking", min_value=0.0, max_value=15.0, value=0.0, step=0.5)
    abstract = st.number_input("Abstract Thinking", min_value=0.0, max_value=5.0, value=0.0, step=0.5)
    critical = st.number_input("Critical Evaluation", min_value=0.0, max_value=10.0, value=0.0, step=0.5)
    math = st.number_input("Math Reasoning", min_value=0.0, max_value=10.0, value=0.0, step=0.5)
    decision = st.number_input("Decision Making", min_value=0.0, max_value=3.5, value=0.0, step=0.5)
    comprehension = st.number_input("Comprehension", min_value=0.0, max_value=10.0, value=0.0, step=0.5)
    spatial = st.number_input("Spatial Intelligence", min_value=0.0, max_value=5.0, value=0.0, step=0.5)
    desired_field = st.selectbox("Desired Field", le_desired_field.classes_)
    coding_marks = st.number_input("💻 Coding Marks (0–20)", min_value=0.0, max_value=20.0, value=0.0, step=0.5)
    long_time = st.number_input("⏱️ Completion Time (minutes)", min_value=0.0, max_value=500.0, value=0.0, step=1.0)


# ================== Prediction ==================
if st.button("Predict SDK Major"):

    input_data = pd.DataFrame([{
        "Age ": int(age),
        "logical_reasoning": float(logical),
        "memory_recall": float(memory),
        "problem_solving": float(problem),
        "analytical_thinking": float(analytical),
        "abstract_thinking": float(abstract),
        "critical_evaluation": float(critical),
        "math_reasoning": float(math),
        "decision_making": float(decision),
        "comprehension": float(comprehension),
        "spatial_intelligence": float(spatial),
        "coding (20 Marks)": float(coding_marks),
        "Long_time": float(long_time),
        "Desired_Field_Encoded": le_desired_field.transform([desired_field])[0],
        "Gender_Encoded": le_gender.transform([gender])[0],
        "student_majer_encoded": le_major.transform([student_major_input])[0]
    }])

    # Feature order as trained
    feature_order = [
        "Age ", "logical_reasoning", "memory_recall", "problem_solving",
        "analytical_thinking", "abstract_thinking", "critical_evaluation",
        "math_reasoning", "decision_making", "comprehension",
        "spatial_intelligence", "coding (20 Marks)", "Long_time",
        "Desired_Field_Encoded", "Gender_Encoded", "student_majer_encoded"
    ]
    input_data = input_data[feature_order]

    pred_encoded = model.predict(input_data)
    pred_sdk_major = le_sdkmajer.inverse_transform(pred_encoded)[0]

    st.success(f"✅ Predicted SDK Major: **{pred_sdk_major}**")
