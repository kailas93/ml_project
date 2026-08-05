import streamlit as st
import pandas as pd
import pickle

# Load model
with open("battery_health_random_forest.pkl", "rb") as file:
    model = pickle.load(file)

st.title("🔋 EV Battery Health Prediction")

total_distance = st.number_input(
    "Total Distance (km)",
    min_value=0.0,
    value=50000.0
)

trip_speed = st.number_input(
    "Average Trip Speed (km/h)",
    min_value=0.0,
    value=45.0
)

ambient_temp = st.number_input(
    "Ambient Temperature (°C)",
    value=28.0
)

trip_duration = st.number_input(
    "Trip Duration (minutes)",
    min_value=0.0,
    value=60.0
)

charging_cycles = st.number_input(
    "Charging Cycles",
    min_value=0,
    value=500
)

fast_charge = st.slider(
    "Fast Charging Ratio (%)",
    0,
    100,
    30
)

battery_temp = st.number_input(
    "Average Battery Temperature (°C)",
    value=32.0
)

if st.button("Predict Battery Health"):

    input_data = pd.DataFrame({
        "total_distance_km":[total_distance],
        "average_trip_speed_kmph":[trip_speed],
        "ambient_temperature_C":[ambient_temp],
        "trip_duration_min":[trip_duration],
        "charging_cycles":[charging_cycles],
        "fast_charging_ratio_%":[fast_charge],
        "average_battery_temperature_C":[battery_temp]
    })

    prediction = model.predict(input_data)[0]

    st.success(f"Predicted Battery Health: {prediction:.2f}%")
