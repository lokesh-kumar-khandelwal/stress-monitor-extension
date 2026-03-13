# AI Stress Predictor – Chrome Extension with Machine Learning

## Overview
AI Stress Predictor is a Chrome Extension that estimates a user's stress level based on lifestyle habits such as screen time, phone usage before sleep, and sleep duration.

The extension communicates with a Python backend API that loads a trained Machine Learning model and returns a predicted stress score.

This project demonstrates an end-to-end AI system combining:

- Machine Learning
- Backend API
- Browser Extension UI

---

## Features

• Predict stress level using a trained ML model  
• Chrome Extension popup interface  
• Flask API backend for model inference  
• Random Forest regression model  
• Clean modular project structure

---

## Project Architecture

User Input (Chrome Extension)
        ↓
popup.js sends request
        ↓
Flask API (/predict)
        ↓
RandomForest ML Model
        ↓
Predicted Stress Score
        ↓
Displayed in Extension

---

## Machine Learning Model

Algorithm used:
Random Forest Regressor

Features used:
- daily_screen_time_hours
- phone_usage_before_sleep_minutes
- sleep_duration_hours

Target variable:
- stress_level

Model file: