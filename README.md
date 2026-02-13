# 🚗 Fuel Efficiency Prediction System

A machine learning-powered web application that predicts vehicle fuel efficiency (MPG) based on various vehicle specifications. Built with Streamlit and featuring an attractive, user-friendly interface.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://fuel-efficiency-predictor.streamlit.app/)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📋 Table of Contents
- [Features](#features)
- [Demo](#demo)
- [Installation](#installation)
- [Usage](#usage)
- [Model Information](#model-information)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

- **AI-Powered Predictions**: Uses a trained machine learning model to predict fuel efficiency
- **Beautiful UI**: Modern gradient background with glassmorphism design
- **User-Friendly Interface**: Easy-to-use input fields for vehicle specifications
- **Real-time Results**: Instant MPG predictions with efficiency ratings
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Three Origin Categories**: Supports USA, Europe, and Japan vehicle origins
- **Visual Feedback**: Color-coded efficiency levels (Low, Medium, High)

## 🎯 Demo

Enter vehicle specifications including:
- Number of Cylinders (3-8)
- Engine Displacement (50-500 cu. inches)
- Horsepower (40-250)
- Weight (1500-5000 lbs)
- Acceleration (8-25 seconds for 0-60 mph)
- Model Year (1970-1982)
- Origin (USA, Europe, Japan)

Get instant predictions with:
- Predicted MPG value
- Efficiency rating (Low/Medium/High)
- Helpful tips and recommendations

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone the Repository
```bash
git clone https://github.com/Bunny422757/fuel-efficiency-prediction.git
cd fuel-efficiency-prediction
```

### Step 2: Create Virtual Environment (Optional but Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

## 💻 Usage

### Run the Application
```bash
streamlit run fuel_efficiency_app.py
```

The application will open automatically in your default web browser at `http://localhost:8501`

### Using the App
1. **Enter Engine Specifications**:
   - Number of cylinders
   - Displacement
   - Horsepower

2. **Enter Vehicle Details**:
   - Weight
   - Acceleration
   - Model year

3. **Select Origin**:
   - Choose between USA, Europe, or Japan

4. **Click "Predict Fuel Efficiency"**:
   - Get instant MPG prediction
   - View efficiency rating
   - Read recommendations

## 🤖 Model Information

The prediction model is trained on historical vehicle data from 1970-1982 and uses the following features:

| Feature | Description | Range |
|---------|-------------|-------|
| Cylinders | Number of engine cylinders | 3-8 |
| Displacement | Engine displacement in cubic inches | 50-500 |
| Horsepower | Engine power output | 40-250 |
| Weight | Vehicle weight in pounds | 1500-5000 |
| Acceleration | Time to accelerate 0-60 mph in seconds | 8-25 |
| Model Year | Year of manufacture | 70-82 |
| Origin | Manufacturing origin (USA/Europe/Japan) | Categorical |

### Model Performance
- **Algorithm**: [Your model type - e.g., Random Forest, Linear Regression, etc.]
- **Accuracy**: [Your model's R² score or accuracy metric]
- **Training Data**: Auto MPG dataset

### Efficiency Classification
- 🔴 **Low Efficiency**: < 15 MPG
- 🟡 **Medium Efficiency**: 15-25 MPG
- 🟢 **High Efficiency**: > 25 MPG

## 📁 Project Structure

```
fuel-efficiency-prediction/
│
├── fuel_efficiency_app.py    # Main Streamlit application
├── best_model.pkl            # Trained ML model
├── scaler.pkl                # Feature scaler
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
├── .gitignore               # Git ignore file
├── LICENSE                  # License file
└── CONTRIBUTING.md          # Contribution guidelines
```

## 🛠️ Technologies Used

- **Python 3.8+**: Core programming language
- **Streamlit**: Web application framework
- **NumPy**: Numerical computations
- **Scikit-learn**: Machine learning model
- **Joblib**: Model serialization
- **HTML/CSS**: Custom styling

## 🎨 Design Features

- **Gradient Background**: Beautiful blue-to-purple gradient
- **Glassmorphism**: Semi-transparent container with backdrop blur
- **Smooth Animations**: Floating elements and hover effects
- **Responsive Layout**: Two-column design for organized inputs
- **Color-Coded Results**: Visual feedback based on efficiency level
- **Modern Typography**: Bold, readable fonts

## 📊 Dataset

This project uses the Auto MPG dataset, which contains:
- 398 instances
- 8 attributes
- Data from 1970-1982 model years
- Three origin categories (USA, Europe, Japan)

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/AmazingFeature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
5. Push to the branch (`git push origin feature/AmazingFeature`)
6. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

Bunny422757
- GitHub: [@Bunny422757](https://github.com/Bunny422757)
- Repository: [fuel-efficiency-prediction](https://github.com/Bunny422757/fuel-efficiency-prediction)

## 🙏 Acknowledgments

- Auto MPG Dataset from UCI Machine Learning Repository
- Streamlit for the amazing framework
- The open-source community

## 📞 Support

If you have any questions or run into issues, please:
- Open an issue on GitHub
- Contact via email
- Check existing issues for solutions

---

⭐ If you found this project helpful, please consider giving it a star!

**Made with ❤️ and Python**
