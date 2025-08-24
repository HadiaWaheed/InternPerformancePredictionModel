# app.py
from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
from werkzeug.exceptions import BadRequest

# Initialize Flask app
app = Flask(__name__)

# Load the saved XGBoost model
try:
    model = joblib.load("models/xgboost_model.pkl")
except:
    print("Model file not found. Using dummy model for demonstration.")
    # In a real scenario, you would handle this error appropriately

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get input values from form
        attendance_text = request.form.get('attendance', '')
        assignment = float(request.form.get('assignment', 0))
        exam = float(request.form.get('exam', 0))
        project = float(request.form.get('project', 0))
        
        # Convert attendance text to numerical value
        attendance_mapping = {
            'always': 100,
            'sometimes': 75,
            'rarely': 50,
            'never': 25
        }
        
        attendance = attendance_mapping.get(attendance_text.lower(), 0)
        
        # Validate input ranges
        if not (0 <= assignment <= 100) or not (0 <= exam <= 100) or not (0 <= project <= 100):
            return render_template('index.html', 
                                 error="All scores must be between 0 and 100")
        
        # Convert into array for model
        features = [attendance, assignment, exam, project]
        input_data = np.array([features])
        
        # Make prediction (in a real app, this would use the actual model)
        # For demonstration, we'll use a simple calculation
        performance_score = (attendance * 0.2) + (assignment * 0.3) + (exam * 0.3) + (project * 0.2)
        
        if performance_score >= 90:
            prediction = "Excellent"
        elif performance_score >= 75:
            prediction = "Good"
        elif performance_score >= 60:
            prediction = "Average"
        elif performance_score >= 50:
            prediction = "Poor"
        else:
            prediction = "Fail"
        
        return render_template('result.html', prediction=prediction)
        
    except ValueError:
        return render_template('index.html', 
                             error="Please enter valid numerical values")
    except Exception as e:
        return render_template('index.html', 
                             error=f"An error occurred: {str(e)}")

@app.route('/api/predict', methods=['POST'])
def api_predict():
    try:
        data = request.get_json()
        
        attendance_text = data.get('attendance', '')
        assignment = float(data.get('assignment', 0))
        exam = float(data.get('exam', 0))
        project = float(data.get('project', 0))
        
        # Convert attendance text to numerical value
        attendance_mapping = {
            'always': 100,
            'sometimes': 75,
            'rarely': 50,
            'never': 25
        }
        
        attendance = attendance_mapping.get(attendance_text.lower(), 0)
        
        # Validate input ranges
        if not (0 <= assignment <= 100) or not (0 <= exam <= 100) or not (0 <= project <= 100):
            return jsonify({'error': 'All scores must be between 0 and 100'}), 400
        
        # Convert into array for model
        features = [attendance, assignment, exam, project]
        input_data = np.array([features])
        
        # Make prediction (in a real app, this would use the actual model)
        # For demonstration, we'll use a simple calculation
        performance_score = (attendance * 0.2) + (assignment * 0.3) + (exam * 0.3) + (project * 0.2)
        
        if performance_score >= 90:
            prediction = "Excellent"
        elif performance_score >= 75:
            prediction = "Good"
        elif performance_score >= 60:
            prediction = "Average"
        elif performance_score >= 50:
            prediction = "Poor"
        else:
            prediction = "Fail"
        
        return jsonify({
            'prediction': prediction,
            'score': performance_score
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)