import streamlit as st
import pandas as pd
import pickle

# Load Models
kmeans = pickle.load(open("kmeans_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
label_encoder = pickle.load(open("label_encoder.pkl", "rb"))

st.set_page_config(page_title="City Lifestyle Clustering", page_icon="🏙️")

st.title("🏙️ City Lifestyle Clustering")
st.write("Enter the city details to find its lifestyle cluster.")

# Country list
countries = list(label_encoder.classes_)

country = st.selectbox("Country", countries)

population_density = st.number_input("Population Density", min_value=0.0)
avg_income = st.number_input("Average Income", min_value=0.0)
internet_penetration = st.slider("Internet Penetration (%)", 0.0, 100.0, 50.0)
avg_rent = st.number_input("Average Rent", min_value=0.0)
air_quality_index = st.number_input("Air Quality Index", min_value=0.0)
public_transport_score = st.slider("Public Transport Score", 0.0, 10.0, 5.0)
happiness_score = st.slider("Happiness Score", 0.0, 10.0, 5.0)
green_space_ratio = st.slider("Green Space Ratio (%)", 0.0, 100.0, 30.0)

if st.button("Predict Cluster"):

    country_encoded = label_encoder.transform([country])[0]

    input_df = pd.DataFrame([{
        "country": country_encoded,
        "population_density": population_density,
        "avg_income": avg_income,
        "internet_penetration": internet_penetration,
        "avg_rent": avg_rent,
        "air_quality_index": air_quality_index,
        "public_transport_score": public_transport_score,
        "happiness_score": happiness_score,
        "green_space_ratio": green_space_ratio
    }])

    input_scaled = scaler.transform(input_df)

    cluster = kmeans.predict(input_scaled)[0]

    st.success(f"Predicted Cluster: {cluster}")

    if cluster == 0:
        st.info("🏘️ Affordable Cities\n\nLower income, lower rent, and average living conditions.")

    elif cluster == 1:
        st.info("💰 Premium Cities\n\nHigh income, high rent, and excellent infrastructure.")

    elif cluster == 2:
        st.info("🌳 Eco-Friendly Cities\n\nHigh green space, cleaner air, and better quality of life.")

    elif cluster == 3:
        st.info("😊 Balanced Lifestyle Cities\n\nGood transport, reasonable rent, and high happiness.")

    else:
        st.info("Cluster description not available.")