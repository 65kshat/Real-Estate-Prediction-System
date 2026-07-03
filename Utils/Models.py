## Models Utilities
## Real Estate Investment Prediction System

import os
import joblib #type: ignore
import pandas as pd #type: ignore
import streamlit as st

from Utils.config import (PRICE_MODEL_PATH, PREPROCESSOR_PATH, FEATURE_COLUMNS_PATH, FINAL_DATASET_PATH)

@st.cache_resource
def load_model():
    return joblib.load(PRICE_MODEL_PATH)

@st.cache_resource
def load_preprocessor():
    return joblib.load(PREPROCESSOR_PATH)

@st.cache_resource
def load_feature_columns():
    return joblib.load(FEATURE_COLUMNS_PATH)

@st.cache_data
def load_dataset():
    return pd.read_csv(FINAL_DATASET_PATH)

@st.cache_resource
def load_all():

    return (load_model(), load_preprocessor(), load_feature_columns(), load_dataset())


def verify_files():
    files = [PRICE_MODEL_PATH, PREPROCESSOR_PATH, FEATURE_COLUMNS_PATH, FINAL_DATASET_PATH]
    missing = [
        file
        for file in files
        if not os.path.exists(file)
    ]

    return {"success": len(missing) == 0, "missing_files": missing}

def model_information():
    model = load_model()

    return {
        "Model Name": type(model).__name__,
        "Dataset": os.path.basename(FINAL_DATASET_PATH),
        "Status": "Loaded Successfully",
        "Feature Count": len(load_feature_columns())
    }