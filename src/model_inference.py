import pandas as pd
import numpy as np
from src.utils import load_model
from datetime import timedelta

def predict_future(model, last_timestamp, periods=24):
    # periods = number of hours to predict
    preds = []
    last_ts = pd.to_datetime(last_timestamp)
    for i in range(1, periods+1):
        ts = last_ts + timedelta(hours=i)
        # features
        hour = ts.hour
        dow = ts.dayofweek
        time_index = (ts - pd.to_datetime("1970-01-01")).total_seconds()/3600.0
        X = np.array([[time_index, hour, dow]])
        pred = model.predict(X)[0]
        preds.append({'ts': ts, 'prediction': float(pred)})
    return preds
