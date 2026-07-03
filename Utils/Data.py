## Data Utilities
## Real Estate Investment Prediction System

import streamlit as st
import pandas as pd #type: ignore
from Utils.Models import load_dataset #type: ignore

@st.cache_data
def get_dataset():
    return load_dataset()

@st.cache_data
def get_property_types():
    df = get_dataset()
    return sorted(df["Property_Type"].unique().tolist())

@st.cache_data
def get_states():
    df = get_dataset()
    return sorted(df["State"].unique().tolist())

@st.cache_data
def get_cities(state):
    df = get_dataset()

    cities = (df[df["State"] == state]
        ["City"].dropna().sort_values().unique().tolist())
    return cities

@st.cache_data
def get_crime_index(state):
    df = get_dataset()

    return round(df[df["State"] == state]
        ["Crime_Index"].mean(), 2)

@st.cache_data
def get_infrastructure(city):
    df = get_dataset()
    
    return round(df[df["City"] == city]
        ["Infrastructure_Score"].mean(), 2)

@st.cache_data
def get_average_price(city):
    df = get_dataset()

    return round(df[df["City"] == city]
        ["Price_in_Lakhs"].mean(), 2)

@st.cache_data
def get_city_data(city):
    df = get_dataset()

    return (df[df["City"] == city].copy())

@st.cache_data
def get_state_data(state):
    df = get_dataset()

    return (df[df["State"] == state].copy())

@st.cache_data
def dataset_summary():
    df = get_dataset()

    summary = {
        "Rows": len(df),
        "Columns": len(df.columns),
        "States": df["State"].nunique(),
        "Cities": df["City"].nunique(),
        "Property Types": df["Property_Type"].nunique(),
        "Average Price": round(df["Price_in_Lakhs"].mean(), 2),
        "Average Crime Index": round(df["Crime_Index"].mean(), 2),
        "Average Infrastructure": round(df["Infrastructure_Score"].mean(), 2)
    }

    return summary

@st.cache_data
def filter_properties(state=None, city=None, property_type=None):
    df = get_dataset()

    if state:
        df = df[df["State"] == state]

    if city:
        df = df[df["City"] == city]

    if property_type:
        df = df[df["Property_Type"] == property_type]

    return df.reset_index(drop=True)