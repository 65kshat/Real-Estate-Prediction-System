## Real Estate Investment Prediction System
## Main Application

import os
import sys
import streamlit as st

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

st.set_page_config(page_title="Real Estate Investment Prediction System", layout="wide", initial_sidebar_state="expanded")


home = st.Page("Home.py", title="Home", default=True)
predictor = st.Page("Price_Predictor.py", title = "Price Predictor")
market = st.Page("Market_Insights.py", title = "Market Insights")
investment = st.Page("Investment_Analyzer.py", title = "Investment Analyzer")
comparison = st.Page("Property_Comparison.py", title = "Property Comparison") 
about = st.Page("About.py", title = "About")  
csv = st.Page("CSV_Predictor.py", title = "CSV Batch Predictor")   
assistant = st.Page("Assistant.py", title = "AI Assistant") 
explainable_ai = st.Page("Explainable_AI.py", title = "Explainable AI")

pg = st.navigation([
    home,
    predictor,
    csv,
    market,
    investment,
    comparison,
    assistant,
    explainable_ai,
    about
])

pg.run()