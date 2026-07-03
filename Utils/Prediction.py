## Prediction Utilities
## Real Estate Investment Prediction System

import pandas as pd #type: ignore
from Utils.Models import (load_model, load_preprocessor, load_feature_columns)

model = load_model()
preprocessor = load_preprocessor()
feature_columns = load_feature_columns()

def prepare_input(property_type, city, state, area, bhk, crime_index, infrastructure_score):
    investment_score = calculate_investment_score(crime_index, infrastructure_score)

    data = pd.DataFrame({
        "Investment_Score": [investment_score],
        "Property_Type": [property_type],
        "City": [city],
        "Area_in_SqFt": [area],
        "State": [state],
        "BHK": [bhk],
        "Crime_Index": [crime_index]
    })

    return data

def predict_price(user_input):
    transformed = preprocessor.transform(user_input)
    prediction = model.predict(transformed)[0]
    return round(float(prediction), 2)

def calculate_investment_score(crime_index, infrastructure_score):
    crime_component = 100 - crime_index
    score = ((0.40 * crime_component) + (0.60 * infrastructure_score))

    return round(score, 2)


def investment_rating(score):
    if score >= 85:
        return "★★★★★ Excellent"

    elif score >= 70:
        return "★★★★☆ Very Good"

    elif score >= 55:
        return "★★★☆☆ Good"

    elif score >= 40:
        return "★★☆☆☆ Average"

    else:
        return "★☆☆☆☆ High Risk"

def calculate_price_per_sqft(predicted_price, area):
   
    return round((predicted_price * 100000) / area, 2)

def predict_property(property_type, city, state, area, bhk, crime_index, infrastructure_score):
    
    user_input = prepare_input(property_type, city, state, area, bhk, crime_index, infrastructure_score)
    predicted_price = predict_price(user_input)
    investment_score = calculate_investment_score(crime_index, infrastructure_score)
    rating = investment_rating(investment_score)
    price_sqft = calculate_price_per_sqft(predicted_price, area)

    return {
        "Predicted Price (Lakhs)": predicted_price,
        "Price per SqFt": price_sqft,
        "Investment Score": investment_score,
        "Investment Rating": rating
    }

def prediction_summary(result):
    summary = f"""

            Predicted Price : ₹{result['Predicted Price (Lakhs)']:.2f} Lakhs

            Price per SqFt : ₹{result['Price per SqFt']:.2f}

            Investment Score : {result['Investment Score']}/100

            Rating : {result['Investment Rating']}

            """

    return summary

def predict_dataframe(df):
    predictions = []

    for _, row in df.iterrows():
        result = predict_property(
            property_type=row["Property_Type"],
            city=row["City"],
            state=row["State"],
            area=row["Area_in_SqFt"],
            bhk=row["BHK"],
            crime_index=row["Crime_Index"],
            infrastructure_score=row["Infrastructure_Score"])

        predictions.append(result["Predicted Price (Lakhs)"])

    df = df.copy()

    df["Predicted_Price_Lakhs"] = predictions

    return df