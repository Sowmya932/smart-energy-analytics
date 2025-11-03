import pandas as pd
import joblib
import os
from pathlib import Path
import boto3
import yaml

def ensure_dir(path):
    Path(path).mkdir(parents=True, exist_ok=True)

def save_model(model, path):
    ensure_dir(Path(path).parent)
    joblib.dump(model, path)

def load_model(path):
    return joblib.load(path)

def upload_to_s3(local_path, bucket, key):
    s3 = boto3.client('s3')
    s3.upload_file(local_path, bucket, key)
