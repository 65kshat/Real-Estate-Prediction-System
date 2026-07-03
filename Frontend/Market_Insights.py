## Market Insights
## Real Estate Investment Prediction System

import streamlit as st
from Utils.UI import (configure_page, page_header, sidebar, footer, section)
from Utils.Models import load_dataset
from Utils.Visualization import (show_dataset_metrics, plot_price_distribution, plot_property_types, plot_top_cities, plot_state_prices, plot_bhk_distribution, plot_area_vs_price, plot_crime_vs_infrastructure, plot_heatmap)

st.set_page_config(page_title="Market Insights", page_icon="📊", layout="wide")
st.title("📊 Explore trends and statistics from the real estate dataset.")

df = load_dataset()

section("Dataset Overview")
show_dataset_metrics(df)

section("Property Price Distribution")
plot_price_distribution(df)

section("Property Type Distribution")
plot_property_types(df)

section("Top 10 Cities")
plot_top_cities(df)

section("Average Property Price by State")
plot_state_prices(df)

section("BHK Distribution")
plot_bhk_distribution(df)

section("Area vs Price")
plot_area_vs_price(df)

section("Crime vs Infrastructure")
plot_crime_vs_infrastructure(df)

section("Correlation Heatmap")
plot_heatmap(df)

footer()

## SIDEBAR

with st.sidebar:
    st.header("📊 Market Insights")

    st.markdown(
        """
        Explore:

        • State-wise Trends

        • Property Distribution

        • Average Prices

        • Crime Index

        • Infrastructure Score

        • Investment Patterns
        """
    )

    st.divider()

    st.success("Use these insights before making investment decisions.")