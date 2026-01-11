# 🏠 House Price Prediction App

A beautiful, modern Flask web application for predicting house prices in Bangalore with a stunning glassmorphism UI.

![House Price Predictor](https://img.shields.io/badge/Flask-3.0-blue)
![Python](https://img.shields.io/badge/Python-3.11-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- **Modern UI Design**: Glassmorphism effects, vibrant gradients, and smooth animations
- **Real-time Predictions**: Instant house price estimates based on multiple parameters
- **Formula-based Model**: Intelligent prediction algorithm using location, size, and amenity data
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **Premium UX**: Loading states, error handling, and animated transitions

## 🚀 Live Demo

[View Live Application](https://your-app-name.onrender.com) _(Update after deployment)_

## 📸 Screenshots

### Prediction Form
Modern interface with glassmorphism effects and intuitive input fields.

### Prediction Result
Beautiful result display with gradient backgrounds and smooth animations.

## 🛠️ Tech Stack

- **Backend**: Flask 3.0, Python 3.11
- **Frontend**: HTML5, CSS3 (Glassmorphism), Vanilla JavaScript
- **Deployment**: Render (Production), Gunicorn (WSGI Server)
- **Design**: Google Fonts (Inter, Poppins), Custom CSS Variables

## 📦 Installation

### Prerequisites
- Python 3.11+
- pip

### Local Development

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/house-price-prediction.git
cd house-price-prediction
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your browser and navigate to `http://localhost:5000`

## 🌐 Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions on deploying to Render.

### Quick Deploy to Render

1. Fork this repository
2. Sign up at [Render](https://render.com)
3. Click "New +" → "Web Service"
4. Connect your GitHub repository
5. Use these settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
6. Deploy!

## 📝 How It Works

The application uses a formula-based prediction model that considers:

- **Location**: 15+ Bangalore localities with specific market multipliers
- **Area Type**: Super built-up, Built-up, Plot, or Carpet area
- **Size**: BHK configuration (1-6 BHK)
- **Square Footage**: Total area in square feet
- **Amenities**: Number of bathrooms and balconies

**Base Formula:**
```
Price (Lakhs) = Base_Price_Per_Sqft × Total_Sqft × Location_Multiplier 
                × Area_Type_Multiplier × Size_Multiplier 
                × Bathroom_Premium × Balcony_Premium
```

## 🎨 UI Features

- **Glassmorphism**: Frosted glass effect with backdrop blur
- **Gradient Backgrounds**: Animated purple-blue-pink gradients
- **Micro-animations**: Hover effects, button interactions, result reveals
- **Dark Theme**: Professional dark mode for reduced eye strain
- **Responsive Layout**: Mobile-first design with flexbox/grid

## 📊 Supported Locations

Electronic City, Whitefield, Marathahalli, Sarjapur Road, Hebbal, HSR Layout, Koramangala, Bannerghatta Road, Yelahanka, JP Nagar, Indiranagar, Jayanagar, Rajaji Nagar, Malleshwaram, and more!

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Created with ❤️ using Flask and modern web technologies.

## 🙏 Acknowledgments

- Flask team for the amazing web framework
- Google Fonts for Inter and Poppins typefaces
- Render for free hosting

---

**Note**: This is a demonstration project. Prices are estimated using a formula-based approach and should not be used for actual real estate decisions.
"# house-price-prediction" 
