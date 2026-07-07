
import streamlit as st
import requests

# ---------------------------
# Page Configuration
# ---------------------------
st.set_page_config(
    page_title="Insurance Premium Predictor",
    page_icon="💰",
    layout="centered"
)

st.title("💰 Insurance Premium Predictor")
st.write("Enter your details below to predict your insurance premium category.")

# ---------------------------
# User Inputs
# ---------------------------
age = st.number_input("Age", min_value=1, max_value=120, value=25)

weight = st.number_input("Weight (kg)", min_value=1.0, value=70.0)

height = st.number_input("Height (meters)", min_value=0.5, max_value=2.5, value=1.75)

income_lpa = st.number_input(
    "Annual Income (LPA)",
    min_value=0.0,
    value=5.0
)

smoker = st.selectbox(
    "Are you a smoker?",
    [False, True]
)

city = st.text_input(
    "City",
    value="Delhi"
)

occupation = st.selectbox(
    "Occupation",
    [
        "retired",
        "freelancer",
        "student",
        "government_job",
        "business_owner",
        "unemployed",
        "private_job"
    ]
)

# ---------------------------
# Predict Button
# ---------------------------
if st.button("Predict Premium"):

    payload = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload
        )

        if response.status_code == 200:

            prediction = response.json()["predicted_category"]

            st.success(f"Predicted Premium Category: {prediction}")

        else:
            st.error("Prediction failed.")
            st.write(response.json())

    except Exception as e:
        st.error("Could not connect to FastAPI server.")
        st.write(e)

