import pandas as pd
import os

def load_and_preprocess_data():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, 'data', 'dataset.csv')
    
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Dataset not found at {data_path}")

    print("Loading data from CSV...")
    df = pd.read_csv(data_path)

    # Grabbing Columns E, F, and G
    features = ['daily_screen_time_hours', 'phone_usage_before_sleep_minutes', 'sleep_duration_hours']
    # Grabbing Column I
    target = 'stress_level'

    df = df.dropna(subset=features + [target])

    X = df[features]
    y = df[target]

    return X, y