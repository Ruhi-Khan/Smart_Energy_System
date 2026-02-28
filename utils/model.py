import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def train_and_predict(data):
    # Convert date to numerical value
    data["date"] = pd.to_datetime(data["date"])
    data["day_number"] = (data["date"] - data["date"].min()).dt.days

    X = data[["day_number"]]
    y = data["units_consumed"]

    model = LinearRegression()
    model.fit(X, y)

    # Predict next day
    next_day = np.array([[data["day_number"].max() + 1]])
    prediction = model.predict(next_day)

    return round(prediction[0], 2)