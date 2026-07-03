## Batch Prediction Utilities
## Real Estate Investment Prediction System

import pandas as pd #type: ignore
from Utils.config import REQUIRED_CSV_COLUMNS
from Utils.Data import (get_crime_index, get_infrastructure)
from Utils.Prediction import (predict_property)

REQUIRED_COLUMNS = REQUIRED_CSV_COLUMNS

def validate_csv(df):
    missing = [col
        for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if len(missing) > 0:
        return False, missing

    return True, []

def batch_predict(df):
    results = []

    for _, row in df.iterrows():
        state = row["State"]
        city = row["City"]
        crime = get_crime_index(state)
        infrastructure = get_infrastructure(city)
        prediction = predict_property(
            property_type=row["Property_Type"],
            city=city,
            state=state,
            area=row["Area_in_SqFt"],
            bhk=row["BHK"],
            crime_index=crime,
            infrastructure_score=infrastructure
        )

        output = row.to_dict()

        output["Crime_Index"] = crime
        output["Infrastructure_Score"] = infrastructure
        output["Predicted_Price_Lakhs"] = prediction["Predicted Price (Lakhs)"]
        output["Price_per_SqFt"] = prediction["Price per SqFt"]
        output["Investment_Score"] = prediction["Investment Score"]
        output["Investment_Rating"] = prediction["Investment Rating"]

        results.append(output)

    return pd.DataFrame(results)