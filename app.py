import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load model and columns
model = joblib.load("best_house_price_model.pkl")
model_columns = joblib.load("model_columns.pkl")

st.title("🏠 House Price Prediction App")

st.write("Enter house details below:")

# User inputs
overall_qual = st.slider("Overall Quality", 1, 10, 5)

gr_liv_area = st.number_input(
    "Ground Living Area (sq ft)",
    min_value=300,
    max_value=6000,
    value=1500
)

total_bsmt_sf = st.number_input(
    "Basement Area (sq ft)",
    min_value=0,
    max_value=5000,
    value=800
)

garage_cars = st.slider(
    "Garage Capacity",
    0,
    5,
    2
)

year_built = st.number_input(
    "Year Built",
    min_value=1870,
    max_value=2025,
    value=2000
)

yr_sold = st.number_input(
    "Year Sold",
    min_value=2006,
    max_value=2010,
    value=2010
)

# Feature engineering
total_living_area = gr_liv_area + total_bsmt_sf
age_at_sale = yr_sold - year_built

# Create dataframe
input_data = pd.DataFrame({
    "OverallQual": [overall_qual],
    "GrLivArea": [gr_liv_area],
    "TotalBsmtSF": [total_bsmt_sf],
    "GarageCars": [garage_cars],
    "YearBuilt": [year_built],
    "YrSold": [yr_sold],
    "TotalLivingArea": [total_living_area],
    "AgeAtSale": [age_at_sale]
})

# Align columns
input_data = input_data.reindex(
    columns=model_columns,
    fill_value=0
)

# Prediction
if st.button("Predict House Price"):

    pred_log = model.predict(input_data)

    pred_price = np.expm1(pred_log)[0]

    st.success(
        f"Estimated House Price: ${pred_price:,.2f}"
    )