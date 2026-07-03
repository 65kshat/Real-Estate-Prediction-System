## Investment Analyzer
## Real Estate Investment Prediction System

import streamlit as st
from Utils.UI import (configure_page, page_header, sidebar, footer, section)
from Utils.Data import (get_states, get_cities, get_crime_index, get_infrastructure, get_average_price)
from Utils.Prediction import (calculate_investment_score, investment_rating)

st.set_page_config(page_title="Investment Analyzer", page_icon="📈", layout="wide")
st.title("📈 Analyze the investment potential of a location.")

section("Select Location")

col1, col2 = st.columns(2)

with col1:
    state = st.selectbox("State", get_states())

with col2:
    city = st.selectbox("City", get_cities(state))

crime = get_crime_index(state)
infra = get_infrastructure(city)
avg_price = get_average_price(city)
score = calculate_investment_score(crime, infra)
rating = investment_rating(score)

section("Investment Overview")
col1, col2, col3, col4 = st.columns(4)

col1.metric("Investment Score", f"{score:.2f}/100")
col2.metric("Crime Index", f"{crime:.2f}")
col3.metric("Infrastructure", f"{infra:.2f}")
col4.metric("Average Price", f"₹{avg_price:.2f} L")
st.success(f"Investment Rating: {rating}")

section("Recommendation")

if score >= 80:
    st.success("Excellent investment opportunity with strong infrastructure and relatively low crime.")

elif score >= 65:
    st.info("Good investment option with balanced risk and infrastructure.")

elif score >= 50:
    st.warning("Average investment opportunity. Further research is recommended.")

else:
    st.error("High investment risk. Consider alternative locations.")

footer()

## SIDEBAR

with st.sidebar:
    st.header("📈 Investment Guide")

    st.markdown(
        """
        Investment Score considers:

        • Crime Index

        • Infrastructure

        • Property Characteristics

        • Location

        Higher scores indicate stronger investment potential.
        """
    )

    st.divider()

    st.info("Scores above 80 are generally considered excellent.")