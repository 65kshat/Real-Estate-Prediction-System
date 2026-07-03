## Visualization Utilities
## Real Estate Investment Prediction System

import matplotlib.pyplot as plt
import pandas as pd #type: ignore
import streamlit as st

def plot_price_distribution(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(df["Price_in_Lakhs"], bins=40)

    ax.set_title("Property Price Distribution")
    ax.set_xlabel("Price (Lakhs)")
    ax.set_ylabel("Count")
    st.pyplot(fig)

def plot_property_types(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    df["Property_Type"].value_counts().plot(kind="bar", ax=ax)

    ax.set_title("Property Types")
    ax.set_xlabel("Property Type")
    ax.set_ylabel("Count")
    plt.xticks(rotation=45)
    st.pyplot(fig)

def plot_top_cities(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    (df["City"].value_counts().head(10).plot(kind="bar", ax=ax))

    ax.set_title("Top 10 Cities")
    ax.set_xlabel("City")
    ax.set_ylabel("Properties")
    plt.xticks(rotation=45)
    st.pyplot(fig)

def plot_state_prices(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    (df.groupby("State")["Price_in_Lakhs"].mean().sort_values(ascending=False).plot(kind="bar", ax=ax))

    ax.set_title("Average Price by State")
    ax.set_ylabel("Price (Lakhs)")
    plt.xticks(rotation=60)
    st.pyplot(fig)

def plot_bhk_distribution(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    (df["BHK"].value_counts().sort_index().plot(kind="bar", ax=ax))

    ax.set_title("BHK Distribution")
    ax.set_xlabel("BHK")
    ax.set_ylabel("Count")
    st.pyplot(fig)

def plot_crime_vs_infrastructure(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.scatter(df["Crime_Index"], df["Infrastructure_Score"], alpha=0.4)

    ax.set_xlabel("Crime Index")
    ax.set_ylabel("Infrastructure Score")
    ax.set_title("Crime vs Infrastructure")
    st.pyplot(fig)

def plot_area_vs_price(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.scatter(df["Area_in_SqFt"], df["Price_in_Lakhs"], alpha=0.3)

    ax.set_xlabel("Area (Sq Ft)")
    ax.set_ylabel("Price (Lakhs)")
    ax.set_title("Area vs Price")
    st.pyplot(fig)

def plot_heatmap(df):
    numeric = df.select_dtypes(include="number")
    corr = numeric.corr()
    fig, ax = plt.subplots(figsize=(10, 5))
    image = ax.imshow(corr)

    ax.set_xticks(range(len(corr.columns)))
    ax.set_yticks(range(len(corr.columns)))

    ax.set_xticklabels(corr.columns, rotation=90)
    ax.set_yticklabels(corr.columns)

    plt.colorbar(image)
    plt.title("Correlation Heatmap")
    st.pyplot(fig)

def show_dataset_metrics(df):
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Properties", len(df))
    col2.metric("States", df["State"].nunique())
    col3.metric("Cities", df["City"].nunique())
    col4.metric("Average Price", f"₹{df['Price_in_Lakhs'].mean():.2f} L")