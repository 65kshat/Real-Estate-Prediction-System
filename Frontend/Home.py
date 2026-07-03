## Home Page
## Real Estate Investment Prediction System


import streamlit as st
from Utils.UI import (configure_page, page_header, sidebar, footer, section)
from Utils.Data import (dataset_summary)

st.set_page_config(page_title="Real Estate Investment Prediction System", page_icon="🏡", layout="wide")
st.title("🏡 AI-Powered Property Price Prediction & Investment Analysis")

page_header("", "")

st.markdown("""
Welcome to the **Real Estate Investment Prediction System**.

This application combines **Machine Learning** with **real estate analytics**
to estimate property prices and provide investment insights across India.

Use the navigation menu on the left to explore the application's features.
""")

section("Dataset Overview")

summary = dataset_summary()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Properties", f"{summary['Rows']:,}")
col2.metric("States", summary["States"])
col3.metric("Cities", summary["Cities"])
col4.metric("Property Types", summary["Property Types"])

col5, col6, col7 = st.columns(3)

col5.metric("Average Price", f"₹{summary['Average Price']:.2f} L")
col6.metric("Average Crime Index", f"{summary['Average Crime Index']:.2f}")
col7.metric("Infrastructure Score", f"{summary['Average Infrastructure']:.2f}")

section("Features")

st.markdown("""
###  Price Prediction
Predict property prices using a trained Machine Learning model.

###  Investment Analysis
Evaluate the investment potential of a property using crime and infrastructure indicators.

###  Market Insights
Explore trends in prices, property types, cities, and states.

###  Property Comparison
Compare multiple properties before making an investment decision.
""")

section("Technologies Used")

tech1, tech2, tech3, tech4 = st.columns(4)

tech1.info("Python")
tech2.info("Scikit-Learn")
tech3.info("Pandas")
tech4.info("Streamlit")

section("Machine Learning Model")

st.markdown("""
- Regression-based Property Price Prediction
- Preprocessing Pipeline using Scikit-Learn
- Trained on a cleaned dataset of over **268,000** properties
- Supports **22 states** and **289 cities** across India
""")

section("Developer")
st.success("""
Developed as part of the Data Vidwan Internship Project.

Author: Akshat Sohni
""")

footer()

## SIDEBAR

with st.sidebar:
    st.header("🏡 Quick Navigation")

    st.markdown(
        """
        Welcome to the Real Estate Investment Prediction System.

        ### Explore

        • 💰 Price Prediction

        • 📊 Market Insights

        • 📈 Investment Analysis

        • ⚖ Property Comparison

        • 📂 CSV Batch Prediction

        • 🤖 AI Assistant
        """
    )

    st.divider()

    st.info("Navigate through the pages using the menu above.")