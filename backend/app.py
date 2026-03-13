from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os
import pandas as pd

app = Flask(__name__)
# CORS allows your Chrome Extension to talk to this local server securely
CORS(app)

# 1. Safely locate and load the AI Brain you trained
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'ml_model', 'stress_model.joblib')

model = None
try:
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
        print("✅ AI Brain loaded successfully!")
    else:
        print(f"❌ Error: Model file not found at {MODEL_PATH}")
except Exception as e:
    print(f"❌ Error loading model: {e}")

# 2. Create the API endpoint that the Chrome Extension will call
@app.route('/predict', methods=['POST'])
def predict_stress():
    # The Pythonic check to ensure the model loaded properly
    if model is None:
        return jsonify({"error": "Model is not available. Did you train it?"}), 500

    # Get the JSON data sent by the Chrome Extension
    data = request.json
    
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    try:
        # Extract the numbers (default to 0 if the extension forgets to send something)
        screen_time = float(data.get('daily_screen_time_hours', 0))
        phone_before_sleep = float(data.get('phone_usage_before_sleep_minutes', 0))
        sleep_duration = float(data.get('sleep_duration_hours', 0))

        # Format the data exactly how the Random Forest model expects it
        input_df = pd.DataFrame([[screen_time, phone_before_sleep, sleep_duration]], 
                                columns=['daily_screen_time_hours', 'phone_usage_before_sleep_minutes', 'sleep_duration_hours'])

        # Ask the AI for a prediction
        prediction = model.predict(input_df)[0]

        # Send the result back to the extension
        return jsonify({"predicted_stress_level": round(prediction, 2)})

    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    # Run the server on port 5000, preventing the double-load issue
    print("🚀 Starting Flask API Server on http://localhost:5000")
    app.run(debug=True, port=5000, use_reloader=False)