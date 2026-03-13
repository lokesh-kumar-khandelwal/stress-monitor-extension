from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
import joblib
import os
from preprocess import load_and_preprocess_data

def train():
    print("Starting ML Pipeline...")
    try:
        X, y = load_and_preprocess_data()
    except Exception as e:
        print(f"Error loading data: {e}")
        return

    print("Splitting data for training (80%) and testing (20%)...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("Training the Random Forest Regressor model... please wait.")
    # Notice we use Regressor here because we are predicting a decimal number
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Test the model and find out how close its guesses are on average
    predictions = model.predict(X_test)
    error = mean_absolute_error(y_test, predictions)
    
    print(f"Model trained successfully!")
    print(f"Average Prediction Error: +/- {error:.2f} stress points (on a 1-10 scale)")

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    model_output_path = os.path.join(base_dir, 'ml_model', 'stress_model.joblib')
    
    joblib.dump(model, model_output_path)
    print(f"Success! Model saved to: {model_output_path}")

if __name__ == "__main__":
    train()