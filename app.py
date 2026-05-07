import streamlit as st
import numpy as np
import pickle

st.title("Car Price Prediction")

st.write("Enter car details")

model = pickle.load(open("model.pkl", "rb"))

Present_Price = st.number_input("Present Price")

Kms_Driven = st.number_input("Kilometers Driven")

Owner = st.number_input("Number of Previous Owners")

Car_Age = st.number_input("Car Age")

Fuel_Type_Petrol = st.selectbox(
    "Fuel Type Petrol",
    [0, 1]
)

Seller_Type_Individual = st.selectbox(
    "Seller Type Individual",
    [0, 1]
)

Transmission_Manual = st.selectbox(
    "Transmission Manual",
    [0, 1]
)

if st.button("Predict Price"):

    features = np.array([[
        Present_Price,
        Kms_Driven,
        Owner,
        Car_Age,
        Fuel_Type_Petrol,
        Seller_Type_Individual,
        Transmission_Manual
    ]])

    prediction = model.predict(features)

    st.success(
        f"Estimated Selling Price: {round(prediction[0], 2)}"
    )