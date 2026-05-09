import streamlit as st
import requests

# FastAPI URL
API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Price Prediction App")
st.write("Enter house details below:")

# User inputs
area = st.number_input(
    "Area",
    min_value=300,
    max_value=20000,
    value=7420
)

bedrooms = st.slider("Bedrooms", 1, 10, 4)
bathrooms = st.slider("Bathrooms", 1, 5, 2)
stories = st.slider("Stories", 1, 5, 3)

mainroad = st.selectbox("Main Road", ["yes", "no"])
guestroom = st.selectbox("Guest Room", ["yes", "no"])
basement = st.selectbox("Basement", ["yes", "no"])
hotwaterheating = st.selectbox("Hot Water Heating", ["yes", "no"])
airconditioning = st.selectbox("Air Conditioning", ["yes", "no"])

parking = st.slider("Parking", 0, 5, 2)

prefarea = st.selectbox("Preferred Area", ["yes", "no"])
furnishingstatus = st.selectbox(
    "Furnishing Status",
    ["furnished", "semi-furnished", "unfurnished"]
)

if st.button("Predict House Price"):
    payload = {
        "area": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "stories": stories,
        "mainroad": mainroad,
        "guestroom": guestroom,
        "basement": basement,
        "hotwaterheating": hotwaterheating,
        "airconditioning": airconditioning,
        "parking": parking,
        "prefarea": prefarea,
        "furnishingstatus": furnishingstatus
    }

    try:
        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            result = response.json()
            prediction = result["predicted_house_price"]

            st.success(f"Predicted House Price: {prediction}")
        else:
            st.error("Prediction failed. Please check FastAPI response.")
            st.write(response.text)

    except requests.exceptions.ConnectionError:
        st.error("FastAPI server is not running. Start it using: uvicorn api:app --reload")