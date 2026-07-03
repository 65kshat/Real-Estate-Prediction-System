## Configuration File
## Real Estate Investment Prediction System

import os

APP_NAME = "Real Estate Investment Prediction System"
APP_VERSION = "1.0.0"
AUTHOR = "Akshat Sohni"
DESCRIPTION = ("AI-Powered Property Price Prediction and Investment Analysis")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(BASE_DIR, "Datasets", "Final_Dataset.csv")
MODEL_PATH = os.path.join(BASE_DIR, "Models", "Best_Model.pkl")
PREPROCESSOR_PATH = os.path.join(BASE_DIR, "Models", "Preprocessor.pkl")
FEATURE_COLUMNS_PATH = os.path.join(BASE_DIR, "Models", "Feature_Columns.pkl")
ASSETS_DIR = os.path.join(BASE_DIR, "Assets")

DEFAULT_AREA = 1200
DEFAULT_BHK = 2

PRIMARY_COLOR = "#2E8B57"
SECONDARY_COLOR = "#4682B4"
SUCCESS_COLOR = "#32CD32"
WARNING_COLOR = "#FFA500"
ERROR_COLOR = "#DC143C"
BACKGROUND_COLOR = "#F8F9FA"


EXCELLENT_SCORE = 85
VERY_GOOD_SCORE = 70
GOOD_SCORE = 55
AVERAGE_SCORE = 40