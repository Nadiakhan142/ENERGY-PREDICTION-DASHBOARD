
from flask import Flask, render_template, request
import pandas as pd
import joblib
import os

# Initialize Flask
app = Flask(__name__)

# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load trained objects
model = joblib.load(
    os.path.join(BASE_DIR, "models", "energy_model.pkl")
)

preprocessor = joblib.load(
    os.path.join(BASE_DIR, "models", "preprocessor.pkl")
)

scaler = joblib.load(
    os.path.join(BASE_DIR, "models", "scaler.pkl")
)

# Original input feature names
feature_names = [
    'Lagging_Current_Reactive.Power_kVarh',
    'Leading_Current_Reactive_Power_kVarh',
    'Lagging_Current_Power_Factor',
    'Leading_Current_Power_Factor',
    'NSM',
    'WeekStatus',
    'Day_of_week',
    'Load_Type',
    'hour',
    'month',
    'is_weekend',
    'Power Factor Ratio'
]

# Numerical features
numeric_features = [
    'Lagging_Current_Reactive.Power_kVarh',
    'Leading_Current_Reactive_Power_kVarh',
    'Lagging_Current_Power_Factor',
    'Leading_Current_Power_Factor',
    'NSM',
    'hour',
    'month',
    'is_weekend',
    'Power Factor Ratio'
]

# Categorical features
categorical_features = [
    'WeekStatus',
    'Day_of_week',
    'Load_Type'
]


# Home page
@app.route("/")
def home():

    return render_template(
        "index.html",
        feature_names=feature_names,
        numeric_features=numeric_features,
        categorical_features=categorical_features,
        prediction=None,
        error=None
    )


# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    try:

        # Collect user input
        input_values = {}

        for feature in numeric_features:
            input_values[feature] = float(
                request.form[feature]
            )

        for feature in categorical_features:
            input_values[feature] = request.form[feature]

        # Create DataFrame
        input_df = pd.DataFrame(
            [input_values],
            columns=feature_names
        )

        # Step 1: Preprocess 12 original features
        processed_data = preprocessor.transform(input_df)

        # Step 2: Scale processed features
        scaled_data = scaler.transform(processed_data)

        # Step 3: Predict energy consumption
        prediction = model.predict(scaled_data)[0]

        # Display prediction
        return render_template(
            "index.html",
            feature_names=feature_names,
            numeric_features=numeric_features,
            categorical_features=categorical_features,
            prediction=round(float(prediction), 2),
            error=None
        )

    except Exception as e:

        return render_template(
            "index.html",
            feature_names=feature_names,
            numeric_features=numeric_features,
            categorical_features=categorical_features,
            prediction=None,
            error=str(e)
        )


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)
