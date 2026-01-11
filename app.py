from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import pickle
import pandas as pd
import numpy as np
import os

app = Flask(__name__)
CORS(app)

# Location-based price multipliers (based on Bangalore real estate market)
LOCATION_MULTIPLIERS = {
    'Electronic City': 0.85,
    'Whitefield': 1.1,
    'Marathahalli': 1.05,
    'Sarjapur Road': 0.9,
    'Sarjapur  Road': 0.9,
    'Hebbal': 1.15,
    'HSR Layout': 1.2,
    'Koramangala': 1.3,
    'Bannerghatta Road': 0.95,
    'Yelahanka': 0.88,
    'JP Nagar': 1.0,
    'Indiranagar': 1.35,
    'Jayanagar': 1.15,
    'Rajaji Nagar': 1.1,
    'Malleshwaram': 1.2,
}

# Area type multipliers
AREA_TYPE_MULTIPLIERS = {
    'Super built-up  Area': 1.0,
    'Built-up  Area': 0.95,
    'Plot  Area': 1.1,
    'Carpet  Area': 0.9,
}

# BHK multipliers for size
SIZE_MULTIPLIERS = {
    '1 BHK': 0.7,
    '2 BHK': 1.0,
    '3 BHK': 1.4,
    '4 BHK': 1.9,
    '5 BHK': 2.5,
    '6 BHK': 3.0,
    '1 Bedroom': 0.7,
    '2 Bedroom': 1.0,
    '3 Bedroom': 1.4,
    '4 Bedroom': 1.9,
}

def predict_price(total_sqft, location, size, area_type, bath, balcony):
    """
    Predict house price using a formula-based approach.
    Returns price in Lakhs (Indian number system).
    """
    # Base price per sqft in Bangalore (in Lakhs per sqft)
    base_price_per_sqft = 0.04  # ₹4000 per sqft average
    
    # Calculate base price
    price = total_sqft * base_price_per_sqft
    
    # Apply location multiplier
    location_mult = LOCATION_MULTIPLIERS.get(location, 1.0)
    price *= location_mult
    
    # Apply area type multiplier
    area_mult = AREA_TYPE_MULTIPLIERS.get(area_type, 1.0)
    price *= area_mult
    
    # Apply size multiplier
    size_mult = SIZE_MULTIPLIERS.get(size, 1.0)
    price *= size_mult
    
    # Add premium for additional bathrooms (beyond 1)
    if bath > 1:
        price *= (1 + (bath - 1) * 0.05)
    
    # Add premium for balconies
    if balcony > 0:
        price *= (1 + balcony * 0.03)
    
    return price

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['area_type', 'location', 'size', 'total_sqft', 'bath', 'balcony']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Extract features
        area_type = data['area_type']
        location = data['location']
        size = data['size']
        total_sqft = float(data['total_sqft'])
        bath = int(data['bath'])
        balcony = int(data['balcony'])
        
        # Validate inputs
        if total_sqft <= 0:
            return jsonify({'error': 'Total square feet must be positive'}), 400
        if bath < 0 or balcony < 0:
            return jsonify({'error': 'Bath and balcony counts must be non-negative'}), 400
        
        # Make prediction using formula-based approach
        prediction = predict_price(total_sqft, location, size, area_type, bath, balcony)
        
        # Ensure non-negative prediction
        prediction = max(0, prediction)
        
        return jsonify({
            'success': True,
            'prediction': round(prediction, 2),
            'input': {
                'area_type': area_type,
                'location': location,
                'size': size,
                'total_sqft': total_sqft,
                'bath': bath,
                'balcony': balcony
            }
        })
        
    except ValueError as e:
        return jsonify({'error': f'Invalid input value: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

if __name__ == '__main__':
    # Get port from environment variable (for deployment) or use 5000 for local
    port = int(os.environ.get('PORT', 5000))
    
    print("\n" + "="*50)
    print("🏠 House Price Prediction App")
    print("="*50)
    print("✓ Using formula-based prediction model")
    print(f"✓ Server running on port: {port}")
    print("Press Ctrl+C to stop")
    print("="*50 + "\n")
    
    # Use debug=False for production deployment
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    app.run(debug=debug_mode, host='0.0.0.0', port=port)
