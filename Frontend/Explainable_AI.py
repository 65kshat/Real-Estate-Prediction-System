## Explainable AI
## Real Estate Investment Prediction System

import os
import pandas as pd  #type: ignore
import streamlit as st

st.set_page_config(page_title="Explainable AI", page_icon="🧠", layout="wide")
st.title("🧠 Explainable AI & Advanced Analytics")

st.markdown(
"""
Understand how the Machine Learning model predicts
property prices using Explainable Artificial Intelligence (SHAP).

The visualizations below illustrate:

- Feature importance
- Global model behaviour
- Individual prediction explanation
- Best investment opportunities
"""
)

st.divider()

SUMMARY_PLOT = r"Notebooks\SHAP Outputs\summary_plot.png"
FEATURE_IMPORTANCE_PLOT = r"Notebooks\SHAP Outputs\feature_importance.png"
WATERFALL_PLOT = r"Notebooks\SHAP Outputs\waterfall_plot.png"
TOP_FEATURES = r"Datasets\feature_importance.csv"
TOP_PROPERTIES = r"Datasets\Top10InvestmentProperties.csv"


st.header("📊 SHAP Summary Plot")

st.markdown(
"""
The SHAP Summary Plot provides a global explanation of
the trained CatBoost model.

Every point represents one property.

Feature colours indicate whether the feature has a
high or low value, while the horizontal position
shows how much that feature influenced the prediction.
"""
)

if os.path.exists(SUMMARY_PLOT):
    st.image(SUMMARY_PLOT, use_container_width=True)

else:
    st.warning("Summary Plot not found.")

st.divider()

st.header("🏆 Feature Importance")

st.markdown(
"""
This visualization ranks the features according to
their average impact on the prediction.

Features appearing at the top contribute the most
towards determining the final property price.
"""
)

left, right = st.columns([2,1])

with left:
    if os.path.exists(FEATURE_IMPORTANCE_PLOT):
        st.image(FEATURE_IMPORTANCE_PLOT, use_container_width=True)

    else:
        st.warning("Feature Importance Plot not found.")

with right:
    if os.path.exists(TOP_FEATURES):
        df = pd.read_csv(TOP_FEATURES)
        st.dataframe(df, use_container_width=True, hide_index=True)

    else:
        st.warning("Top Feature CSV not found.")

st.divider()

st.header("🔍 Individual Prediction Explanation")

st.markdown(
"""
The SHAP Waterfall Plot explains how a single prediction
was produced by the model.

Positive feature contributions push the predicted price
higher, while negative contributions reduce it.

This provides transparency into individual predictions.
"""
)

if os.path.exists(WATERFALL_PLOT):
    st.image(WATERFALL_PLOT, use_container_width=True)

else:
    st.warning("Waterfall Plot not found.")

st.divider()

st.header("🏡 Top 10 Investment Opportunities")

st.markdown(
"""
Based on the calculated Investment Score, the following
properties demonstrate the strongest investment potential
within the dataset.
"""
)

if os.path.exists(TOP_PROPERTIES):
    properties = pd.read_csv(TOP_PROPERTIES)
    st.dataframe(properties, use_container_width=True, hide_index=True)

else:
    st.warning("Top Investment Properties file not found.")

st.divider()

st.header("💡 Key Insights")
c1, c2 = st.columns(2)

with c1:
    st.success(
        """
        **Model Observations**

        • Location strongly influences price.

        • Larger properties generally receive
        higher predicted values.

        • Infrastructure positively impacts
        investment potential.

        • Crime Index negatively affects
        property valuation.
        """
    )

with c2:
    st.info(
        """
        **Explainable AI Benefits**

        ✔ Transparent Predictions

        ✔ Increased User Trust

        ✔ Feature-Level Interpretability

        ✔ Better Investment Decisions

        ✔ Reduced Black-Box Behaviour
        """
    )

st.divider()

st.header("📘 Explainable AI Summary")

st.markdown(
"""
This dashboard demonstrates how Explainable Artificial
Intelligence (XAI) techniques improve transparency in
machine learning models.

Using SHAP (SHapley Additive exPlanations), the prediction
process can be interpreted at both the global and local
levels, allowing users to understand which features
contribute most towards property price estimation.

Together with Investment Analysis and Property Ranking,
these visualizations support informed and trustworthy
real estate investment decisions.
"""
)

# SIDEBAR
with st.sidebar:
    st.header("🧠 Explainable AI")

    st.markdown(
        """
        ### This Page Includes

        • SHAP Summary Plot

        • Feature Importance

        • Waterfall Plot

        • Top 10 Features

        • Top 10 Investment Opportunities

        ### Purpose

        Explain how the machine learning
        model makes predictions.
        """
    )

    st.divider()

    st.info(
        "Explainable AI improves model transparency "
        "and builds confidence in AI-assisted decisions.")

    st.divider()