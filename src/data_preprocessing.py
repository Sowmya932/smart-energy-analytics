import pandas as pd
import numpy as np

def load_and_preprocess(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path, parse_dates=['timestamp'])
    # ensure sorted
    df = df.sort_values(['region','device_id','timestamp'])
    # basic resampling to hourly if needed (assumes timestamp frequency)
    # pivot or aggregate per region/time if desired:
    agg = df.groupby([pd.Grouper(key='timestamp', freq='H'),'region']).consumption_kwh.sum().reset_index()
    agg = agg.rename(columns={'timestamp':'ts','consumption_kwh':'consumption'})
    return agg
