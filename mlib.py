
import joblib
import pandas as pd
import math

model = joblib.load("model.joblib")


def predict_height(weight):

    weight = float(weight)

    if not math.isfinite(weight) or weight <= 0:
        raise ValueError("Weight must be a positive number")

    data = pd.DataFrame({"Weight": [weight]})

    prediction = model.predict(data)[0]

    return round(float(prediction), 2)


def convert_height(height):

    total_inches = round(height)

    feet = total_inches // 12
    inches = total_inches % 12

    return f"{feet} feet {inches} inches"
