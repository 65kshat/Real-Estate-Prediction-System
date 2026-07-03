## Price Predictor
## Real Estate Investment Prediction System

import streamlit as st
from Utils.UI import (configure_page, page_header, sidebar, footer, section, metric_row, success)
from Utils.Data import (get_states, get_cities, get_property_types, get_crime_index, get_infrastructure)
from Utils.Prediction import (predict_property, prediction_summary)

st.set_page_config(page_title="Property Price Predictor", page_icon="💰", layout="wide")
st.title("💰 Predict the market price of a property using Machine Learning.")


section("Property Details")
col1, col2 = st.columns(2)

with col1:
    state = st.selectbox("State", get_states())
    city = st.selectbox("City", get_cities(state))
    property_type = st.selectbox("Property Type", get_property_types())

with col2:
    area = st.number_input("Area (Sq Ft)", min_value=100, max_value=100000, value=1200, step=50)
    bhk = st.number_input("BHK", min_value=1, max_value=20, value=2, step=1)

if st.button("Predict Property Price", use_container_width=True):
    crime_index = get_crime_index(state)
    infrastructure_score = get_infrastructure(city)
    result = predict_property(property_type, city, state, area, bhk, crime_index, infrastructure_score)
    success("Prediction Completed Successfully!")

    section("Prediction Results")
    metric_row(
        result["Predicted Price (Lakhs)"],
        result["Investment Score"],
        result["Investment Rating"],
        result["Price per SqFt"]
    )

    st.markdown("---")
    st.subheader("Prediction Summary")

    st.text(prediction_summary(result))
    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Crime Index", crime_index)

    with col2:
        st.metric("Infrastructure Score", infrastructure_score)

footer()

## SIDEBAR

with st.sidebar:
    st.header("💰 Prediction Tips")

    st.markdown(
        """
        ### Required Information

        • Select State

        • Select City

        • Choose Property Type

        • Enter Area

        • Enter BHK

        The system automatically calculates Crime Index and Infrastructure Score.
        """
    )

    st.divider()

    st.success("Higher investment scores generally indicate better long-term investment opportunities.")