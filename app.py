
import streamlit as st
import pandas as pd
import pickle

model = pickle.load(open('model.pkl', 'rb'))
features = pickle.load(open('features.pkl', 'rb'))

st.title("🏠 House Price Prediction")

area = st.number_input("Area (sq ft)", min_value=0)
bedrooms = st.number_input("Bedrooms", min_value=0)
bathrooms = st.number_input("Bathrooms", min_value=0)
stories = st.number_input("Stories", min_value=0)
parking = st.number_input("Parking", min_value=0)

if st.button("Predict Price"):

    data = {
        "area": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "stories": stories,
        "parking": parking
    }

    df = pd.DataFrame([data])

    for col in features:
        if col not in df.columns:
            df[col] = 0

    df = df[features]

    prediction = model.predict(df)[0]

    st.success(f"Predicted House Price: ₹ {prediction:,.0f}")
