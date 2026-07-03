# 🏡 Real Estate Investment Prediction System

> An AI-powered Real Estate Investment Prediction System built using **Machine Learning**, **Explainable AI (SHAP)**, and **Streamlit** to predict property prices and assist users in making informed investment decisions.

---

## 📖 Project Overview

The **Real Estate Investment Prediction System** is an end-to-end machine learning application designed to estimate residential property prices while providing investment insights through interactive visualizations and Explainable Artificial Intelligence (XAI).

Unlike traditional property valuation systems that only estimate prices, this application integrates:

- 📈 Property Price Prediction
- 💰 Investment Analysis
- 📊 Market Insights
- 🏘 Property Comparison
- 📂 CSV Batch Prediction
- 🤖 AI Chatbot Assistant
- 🔍 Explainable AI using SHAP

The project demonstrates the complete machine learning workflow, from data preprocessing and model development to deployment using a multi-page Streamlit application.

---

# 🚀 Features

### 🏠 Property Price Prediction

Predict residential property prices using a trained **CatBoost Regression Model**.

---

### 💹 Investment Analysis

Evaluate investment opportunities using:

- Crime Index
- Infrastructure Score
- Investment Score
- Investment Rating

---

### 📊 Market Insights

Interactive dashboards displaying:

- Property Price Distribution
- Area Distribution
- Crime Analysis
- Infrastructure Analysis
- Correlation Heatmaps
- Property Statistics

---

### 🏘 Property Comparison

Compare multiple properties simultaneously to identify the best investment opportunity.

---

### 📂 CSV Batch Prediction

Upload CSV files containing multiple property records and generate predictions in bulk.

---

### 🔍 Explainable AI (SHAP)

Understand **why** the model predicts a particular property price using:

- SHAP Summary Plot
- Feature Importance Plot
- SHAP Waterfall Plot

---

### 🤖 AI Assistant

A custom NLP-based chatbot capable of answering project-related questions and assisting users throughout the application.

---

# 🛠 Technology Stack

## Programming Language

- Python 3.10

## Machine Learning

- CatBoost
- Scikit-learn
- SHAP

## Data Processing

- Pandas
- NumPy

## Visualization

- Plotly
- Matplotlib

## Web Application

- Streamlit

## NLP Chatbot

- PyTorch
- NLTK

---

# 📁 Project Structure

```
Real Estate Investment Prediction System
│
├── Chatbot
│
├── Datasets
│   ├── Final_Dataset.csv
│   ├── housing.csv
│   ├── crimes.csv
│   └── ICT_Subdimension_Dataset.csv
│
├── Frontend
│   ├── Home.py
│   ├── About.py
│   ├── Price_Predictor.py
│   ├── Investment_Analyzer.py
│   ├── Property_Comparison.py
│   ├── Market_Insights.py
│   ├── CSV_Predictor.py
│   ├── Explainable_AI.py
│   ├── Assistant.py
│   └── app.py
│
├── Models
│
├── Notebooks
│
├── Utils
│
├── requirements.txt
│
└── README.md
```

---

# ⚙️ Machine Learning Pipeline

```
Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Data Preprocessing
      │
      ▼
Feature Engineering
      │
      ▼
Exploratory Data Analysis
      │
      ▼
Model Training
      │
      ▼
Model Evaluation
      │
      ▼
CatBoost Selection
      │
      ▼
Explainable AI (SHAP)
      │
      ▼
Streamlit Deployment
```

---

# 📊 Dataset Information

The final dataset was created by integrating multiple publicly available datasets containing:

- Residential Property Information
- Crime Statistics
- Infrastructure Indicators

### Final Dataset

- 268,162 Property Records
- Multiple States
- Multiple Cities
- Residential Property Types

---

# 📈 Model Used

**Final Model**

✅ CatBoost Regressor

Reasons for Selection:

- High prediction accuracy
- Excellent handling of categorical features
- Robust performance
- Faster inference
- Minimal preprocessing requirements

---

# 🔍 Explainable AI

The application integrates **SHAP (SHapley Additive exPlanations)** to improve model transparency.

Available visualizations include:

- SHAP Summary Plot
- Feature Importance Plot
- Waterfall Plot

These explain how each feature contributes to the predicted property price.

---

# 🖥 Streamlit Application

The deployed application contains the following modules:

- 🏠 Home
- ℹ About
- 💰 Price Predictor
- 📈 Investment Analyzer
- 🏘 Property Comparison
- 📊 Market Insights
- 📂 CSV Batch Prediction
- 🔍 Explainable AI
- 🤖 AI Assistant

---

# ▶️ Installation

Clone the repository

```bash
git clone https://github.com/65kshat/Real-Estate-Prediction-System.git
```

Navigate to the project

```bash
cd Real-Estate-Prediction-System
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Streamlit application

```bash
streamlit run Frontend/app.py
```

---

# 📸 Application Preview

Add screenshots of:

- Home Page
- Price Predictor
- Investment Analyzer
- Market Insights
- Explainable AI
- AI Assistant

---

# 🎯 Future Improvements

- Live Real Estate API Integration
- Property Recommendation System
- Cloud Deployment
- Price Forecasting
- LLM-powered AI Assistant
- User Authentication
- Interactive Maps
- Portfolio Management

---

# 👨‍💻 Author

**Akshat Sohni**

Machine Learning • Data Science • Artificial Intelligence

---

# ⭐ Acknowledgements

This project was developed as part of an AI/ML internship and demonstrates the practical application of Machine Learning, Explainable AI, and Streamlit in solving real-world real estate investment problems.

If you found this project useful, consider giving the repository a ⭐ on GitHub!
