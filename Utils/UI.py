## UI Utilities
## Real Estate Investment Prediction System

import streamlit as st

def configure_page(title):
    st.set_page_config(page_title=title, layout="wide", initial_sidebar_state="expanded")

def page_header(title, subtitle=""):
    st.title(title)

    if subtitle:
        st.caption(subtitle)

    st.divider()

def sidebar():
    st.sidebar.markdown("---")
    st.sidebar.info(
        """
        AI Powered Property
        Price Prediction &
        Investment Analysis
        """
    )
    st.sidebar.markdown("---")

def footer():
    st.divider()
    st.markdown(

        """
        <center>

        Developed using
        Machine Learning +
        Streamlit

        </center>
        """, unsafe_allow_html=True)

def success(message):
    st.success(message)

def error(message):
    st.error(message)

def warning(message):
    st.warning(message)

def info(message):
    st.info(message)

def metric_row(price, score, rating, price_sqft):
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Predicted Price", f"₹{price:.2f} L")
    col2.metric("Investment Score", score)
    col3.metric("Rating", rating)
    col4.metric("₹ / Sq Ft", f"{price_sqft:.2f}")

def section(title):
    st.subheader(title)
    st.divider()

def show_table(df):
    st.dataframe(df, use_container_width=True)

def spacer(lines=1):
    for _ in range(lines):
        st.write("")

def about_card():
    st.info(
        """
        Real Estate Investment Prediction System

        • Machine Learning Powered

        • Built with Streamlit

        • Predicts Property Prices

        • Investment Analysis

        • Market Insights Dashboard
        """
    )

def loading(text="Processing..."):
    return st.spinner(text)