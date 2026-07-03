## Property Comparison
## Real Estate Investment Prediction System

import streamlit as st
from Utils.UI import (configure_page, page_header, sidebar, footer, section)
from Utils.Data import (get_states, get_cities, get_average_price, get_crime_index, get_infrastructure)
from Utils.Prediction import (calculate_investment_score, investment_rating)

st.set_page_config(page_title="Property Comparison", page_icon="⚖️", layout="wide")
st.title("⚖️Compare two locations before making an investment decision.")

page_header("", "")

section("Property A")
col1, col2 = st.columns(2)

with col1:
    state1 = st.selectbox("State", get_states(), key="state1")

with col2:
    city1 = st.selectbox("City", get_cities(state1), key="city1")


section("Property B")
col1, col2 = st.columns(2)

with col1:
    state2 = st.selectbox("State", get_states(), key="state2")

with col2:
    city2 = st.selectbox("City", get_cities(state2), key="city2")


if st.button("Compare Properties", use_container_width=True):

    price1 = get_average_price(city1)
    crime1 = get_crime_index(state1)
    infra1 = get_infrastructure(city1)
    score1 = calculate_investment_score(crime1, infra1)
    rating1 = investment_rating(score1)

    price2 = get_average_price(city2)
    crime2 = get_crime_index(state2)
    infra2 = get_infrastructure(city2)
    score2 = calculate_investment_score(crime2, infra2)
    rating2 = investment_rating(score2)

    section("Comparison Results")

    comparison = {

        "Metric": [
            "Average Price (Lakhs)",
            "Crime Index",
            "Infrastructure",
            "Investment Score",
            "Rating"
        ],

        city1: [
            price1,
            crime1,
            infra1,
            score1,
            rating1
        ],

        city2: [
            price2,
            crime2,
            infra2,
            score2,
            rating2
        ]

    }

    st.dataframe(comparison, use_container_width=True, hide_index=True)
    st.markdown("---")

    if score1 > score2:
        st.success(f"{city1} appears to be the stronger investment option.")

    elif score2 > score1:
        st.success(f"{city2} appears to be the stronger investment option.")

    else:
        st.info("Both locations have similar investment potential.")

footer()

## SIDEBAR

with st.sidebar:
    st.header("⚖️ Comparison Tips")

    st.markdown(
        """
        Compare two properties based on:

        • Predicted Price

        • Investment Score

        • Price per Sq Ft

        • Crime Index

        • Infrastructure Score
        """
    )

    st.divider()

    st.success("Compare similar property types for more meaningful results.")