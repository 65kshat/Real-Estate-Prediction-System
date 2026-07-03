## CSV Batch Predictor
## Real Estate Investment Prediction System

import streamlit as st
import pandas as pd  #type: ignore

from Utils.UI import (page_header, sidebar, footer, section, success, error)
from Utils.CSV import (validate_csv, batch_predict)

st.set_page_config(page_title="CSV Batch Prediction", page_icon="📂", layout="wide")
st.title("📂 Upload a CSV file and predict prices for multiple properties.")

section("Instructions")

st.markdown("""
Your CSV must contain the following columns:

- Property_Type
- State
- City
- Area_in_SqFt
- BHK
""")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])


if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.subheader("Preview")
    st.dataframe(df.head(), use_container_width=True)
    valid, missing = validate_csv(df)

    if not valid:
        error(f"Missing Columns: {', '.join(missing)}")

    else:
        success("CSV Validation Successful")

        if st.button("Run Batch Prediction", use_container_width=True):
            with st.spinner("Predicting..."):
                results = batch_predict(df)
            success("Prediction Completed")
            section("Prediction Results")

            st.dataframe(results, use_container_width=True)
            csv = results.to_csv(index=False).encode("utf-8")

            st.download_button(label="Download Predictions", data=csv, file_name="Predicted_Properties.csv", mime="text/csv", use_container_width=True)
            
footer()

## SIDEBAR

with st.sidebar:
    st.header("📂 CSV Requirements")

    st.markdown(
        """
        Your CSV must contain:

        • Property_Type

        • State

        • City

        • Area_in_SqFt

        • BHK

        The application automatically predicts prices for every property.
        """
    )

    st.divider()

    st.info("Download the results after prediction for further analysis.")