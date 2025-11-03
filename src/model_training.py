import argparse
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
import joblib
from datetime import datetime
from src.utils import save_model
import os

def feature_engineer(df: pd.DataFrame):
    # simple features: time index, hour of day, day of week
    df = df.copy()
    df['hour'] = df['ts'].dt.hour
    df['dayofweek'] = df['ts'].dt.dayofweek
    df['time_index'] = (df['ts'] - df['ts'].min()).dt.total_seconds() / 3600.0
    return df

def train_forecast_model(df: pd.DataFrame, output_path: str):
    df_fe = feature_engineer(df)
    X = df_fe[['time_index','hour','dayofweek']]
    y = df_fe['consumption']
    model = LinearRegression()
    model.fit(X, y)
    save_model(model, output_path)
    print(f"Saved forecast model to {output_path}")
    return model

def train_anomaly_detector(df: pd.DataFrame, output_path: str):
    df_fe = feature_engineer(df)
    X = df_fe[['time_index','hour','dayofweek','consumption']]
    iso = IsolationForest(contamination=0.01, random_state=42)
    iso.fit(X)
    save_model(iso, output_path)
    print(f"Saved anomaly model to {output_path}")
    return iso

def main(args):
    df = pd.read_csv(args.data, parse_dates=['timestamp'])
    df = df.sort_values(['timestamp'])
    # aggregate per hour across regions or choose region filter
    agg = df.groupby(pd.Grouper(key='timestamp', freq='H')).consumption_kwh.sum().reset_index().rename(columns={'timestamp':'ts','consumption_kwh':'consumption'})
    forecast_path = args.output_forecast or "models/forecast_model.pkl"
    anomaly_path = args.output_anom or "models/anom_model.pkl"
    train_forecast_model(agg, forecast_path)
    train_anomaly_detector(agg, anomaly_path)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    parser.add_argument("--output_forecast", default="models/forecast_model.pkl")
    parser.add_argument("--output_anom", default="models/anom_model.pkl")
    args = parser.parse_args()
    main(args)
