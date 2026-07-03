## Configuration File
## Real Estate Investment Prediction System

import os

CONFIG_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(CONFIG_DIR)

FRONTEND_DIR = os.path.join(ROOT_DIR, "Frontend")
UTILS_DIR = os.path.join(ROOT_DIR, "Utils")
MODELS_DIR = os.path.join(ROOT_DIR, "Models")
DATASET_DIR = os.path.join(ROOT_DIR, "Datasets")
CHATBOT_DIR = os.path.join(ROOT_DIR, "Chatbot")
ASSETS_DIR = os.path.join(ROOT_DIR, "Assets")

FINAL_DATASET_PATH = os.path.join(DATASET_DIR, "final_dataset.csv")
INTENTS_PATH = os.path.join(DATASET_DIR, "intents.json")

PRICE_MODEL_PATH = os.path.join(MODELS_DIR, "Best_Model.pkl")
PREPROCESSOR_PATH = os.path.join(MODELS_DIR, "Preprocessor.pkl")
FEATURE_COLUMNS_PATH = os.path.join(MODELS_DIR, "Feature_Columns.pkl")
CHATBOT_MODEL_PATH = os.path.join(MODELS_DIR, "Chat.pth")

CHATBOT_CONFIDENCE = 0.40
BOT_NAME = "Real Estate AI Assistant"
MAX_CHAT_HISTORY = 30

APP_NAME = "Real Estate Investment Prediction System"
APP_VERSION = "1.0"
AUTHOR = "Akshat Sohni"
DESCRIPTION = (
    "An AI-powered Real Estate Investment Prediction "
    "System built using Machine Learning and Streamlit."
)

PRIMARY_COLOR = "#2E8B57"
SECONDARY_COLOR = "#4CAF50"
ACCENT_COLOR = "#2196F3"

DEFAULT_AREA = 1000
DEFAULT_BHK = 2

EXCELLENT_SCORE = 85
GOOD_SCORE = 70
AVERAGE_SCORE = 50

REQUIRED_CSV_COLUMNS = ["Property_Type", "State", "City", "Area_in_SqFt", "BHK"]

if __name__ == "__main__":

    print("=" * 60)
    print("CONFIGURATION")
    print("=" * 60)

    print("ROOT_DIR             :", ROOT_DIR)
    print("FRONTEND_DIR         :", FRONTEND_DIR)
    print("UTILS_DIR            :", UTILS_DIR)
    print("MODELS_DIR           :", MODELS_DIR)
    print("DATASET_DIR          :", DATASET_DIR)
    print("CHATBOT_DIR          :", CHATBOT_DIR)
    print("ASSETS_DIR           :", ASSETS_DIR)

    print()

    print("FINAL_DATASET_PATH   :", FINAL_DATASET_PATH)
    print("INTENTS_PATH         :", INTENTS_PATH)
    print("PRICE_MODEL_PATH     :", PRICE_MODEL_PATH)
    print("PREPROCESSOR_PATH    :", PREPROCESSOR_PATH)
    print("FEATURE_COLUMNS_PATH :", FEATURE_COLUMNS_PATH)
    print("CHATBOT_MODEL_PATH   :", CHATBOT_MODEL_PATH)

    print()

    print("Dataset Exists       :", os.path.exists(FINAL_DATASET_PATH))
    print("Intents Exists       :", os.path.exists(INTENTS_PATH))
    print("Price Model Exists   :", os.path.exists(PRICE_MODEL_PATH))
    print("Preprocessor Exists  :", os.path.exists(PREPROCESSOR_PATH))
    print("Features Exists      :", os.path.exists(FEATURE_COLUMNS_PATH))
    print("Chatbot Exists       :", os.path.exists(CHATBOT_MODEL_PATH))