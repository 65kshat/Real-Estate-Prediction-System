## About
## Real Estate Investment Prediction System


import streamlit as st
from Utils.UI import (configure_page, page_header, sidebar, footer, section)
from config import (APP_NAME, APP_VERSION, AUTHOR, DESCRIPTION)

configure_page("About")

sidebar()

page_header("About", "Project Information")

section("🏡 Project Overview")

st.markdown(f"""
### {APP_NAME}

**Version:** {APP_VERSION}

**Developer:** {AUTHOR}

{DESCRIPTION}
""")

section("Key Features")

st.markdown("""
-  AI-Based Property Price Prediction
-  Investment Score Calculation
-  Market Insights Dashboard
-  Property Comparison
-  Interactive Visualizations
-  Covers 22 States and 289 Cities
""")

section("Machine Learning")

st.markdown("""
The prediction engine uses a supervised machine learning regression model trained on a cleaned real estate dataset containing over **268,000 properties**.

The model incorporates:

- Property Type
- State
- City
- Area
- BHK
- Crime Index
- Investment Score

to estimate market price.
""")

section("Technologies")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("Python")
    st.success("Pandas")
    st.success("NumPy")
    st.success("PyTorch")

with col2:
    st.success("Scikit-Learn")
    st.success("Matplotlib")
    st.success("Joblib")
    st.success("NLP")

with col3:
    st.success("Streamlit")
    st.success("Machine Learning")
    st.success("GitHub")
    st.success("SHAP")

section("Dataset")

st.info("""
Real Estate Dataset

• 268,000+ Properties

• 22 States

• 289 Cities

• Crime Index

• Infrastructure Score

• Investment Score
""")

section("Future Enhancements")

st.markdown("""
- Property image support
- Interactive maps
- Rental price prediction
- Mortgage calculator
- Nearby amenities
- Live property listings
- AI investment recommendations
""")

footer()