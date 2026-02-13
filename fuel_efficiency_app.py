import streamlit as st
import numpy as np
import joblib

# Load model and scaler
model = joblib.load("best_model.pkl")
scaler = joblib.load("scaler.pkl")

# Page configuration
st.set_page_config(page_title="Fuel Efficiency Predictor", page_icon="🚗", layout="centered")

# Custom CSS for attractive design
st.markdown("""
<style>
    /* Main background with gradient */
    .stApp {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #7e22ce 100%);
        background-attachment: fixed;
    }
    
    /* Content container */
    .main .block-container {
        background: rgba(255, 255, 255, 0.98);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.4);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    /* Title styling */
    h1 {
        color: #1e3c72;
        text-align: center;
        font-size: 2.5rem !important;
        font-weight: 800 !important;
        margin-bottom: 0.5rem !important;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    /* Subtitle */
    .subtitle {
        text-align: center;
        color: #2a2a2a;
        font-size: 1.1rem;
        margin-bottom: 2rem;
        font-weight: 600;
    }
    
    /* Section headers */
    h3 {
        color: #2a5298;
        font-weight: 700 !important;
        margin-top: 1rem !important;
        border-bottom: 3px solid #1e3c72;
        padding-bottom: 0.5rem;
        display: inline-block;
    }
    
    /* Input fields styling */
    .stNumberInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #d0d0d0;
        padding: 0.5rem;
        transition: all 0.3s ease;
        font-weight: 600;
        color: #1a1a1a;
        font-size: 1rem;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: #2a5298;
        box-shadow: 0 0 0 3px rgba(42, 82, 152, 0.2);
    }
    
    /* Help text visibility */
    .stTooltipIcon {
        color: #2a5298;
    }
    
    /* All text in general */
    p, span, div {
        color: #1a1a1a;
    }
    
    /* Radio buttons */
    .stRadio > label {
        font-weight: 700;
        color: #1a1a1a;
        font-size: 1rem;
    }
    
    .stRadio > div {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        gap: 1rem;
        border: 2px solid #e0e0e0;
    }
    
    .stRadio > div > label {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8eaf6 100%);
        padding: 0.75rem 1.5rem;
        border-radius: 8px;
        border: 2px solid #d0d0d0;
        transition: all 0.3s ease;
        cursor: pointer;
        font-weight: 700;
        color: #1a1a1a;
    }
    
    .stRadio > div > label:hover {
        border-color: #2a5298;
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(42, 82, 152, 0.3);
    }
    
    .stRadio > div > label > div {
        color: #1a1a1a !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
    }
    
    /* Radio button text */
    .stRadio div[role="radiogroup"] label span {
        color: #1a1a1a !important;
        font-weight: 700 !important;
    }
    
    /* Predict button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #7e22ce 100%);
        color: white;
        font-weight: bold;
        font-size: 1.2rem;
        padding: 0.75rem;
        border-radius: 15px;
        border: none;
        box-shadow: 0 10px 25px rgba(30, 60, 114, 0.4);
        transition: all 0.3s ease;
        margin-top: 1rem;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 15px 35px rgba(30, 60, 114, 0.6);
    }
    
    /* Metric cards */
    [data-testid="stMetricValue"] {
        font-size: 2.5rem;
        color: #1e3c72;
        font-weight: 800;
    }
    
    /* Info box */
    .stInfo {
        background: linear-gradient(135deg, #e0f7fa 0%, #b2ebf2 100%);
        border-left: 5px solid #00acc1;
        border-radius: 10px;
    }
    
    /* Success box */
    .stSuccess {
        background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%);
        border-left: 5px solid #66bb6a;
        border-radius: 10px;
    }
    
    /* Warning box */
    .stWarning {
        background: linear-gradient(135deg, #fff3e0 0%, #ffe0b2 100%);
        border-left: 5px solid #ffa726;
        border-radius: 10px;
    }
    
    /* Error box */
    .stError {
        background: linear-gradient(135deg, #ffebee 0%, #ffcdd2 100%);
        border-left: 5px solid #ef5350;
        border-radius: 10px;
    }
    
    /* Result card */
    .result-card {
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
    }
    
    .result-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.15);
    }
    
    /* Decorative elements */
    .decoration {
        text-align: center;
        font-size: 3rem;
        margin: 1rem 0;
        animation: float 3s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    /* Footer */
    .footer {
        text-align: center;
        color: #2a2a2a;
        padding: 1rem;
        margin-top: 2rem;
        border-top: 2px solid #d0d0d0;
        font-style: italic;
        font-weight: 600;
    }
    
    /* Labels */
    label {
        font-weight: 700 !important;
        color: #1a1a1a !important;
        font-size: 0.95rem !important;
    }
    
    /* Input labels specifically */
    .stNumberInput label, .stRadio label, .stSelectbox label {
        color: #1a1a1a !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
    }
    
    /* Columns */
    [data-testid="column"] {
        background: rgba(30, 60, 114, 0.05);
        padding: 1rem;
        border-radius: 15px;
        margin: 0.5rem;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Tooltip styling */
    .stTooltipIcon {
        color: #2a5298;
    }
    
    /* Spinner */
    .stSpinner > div {
        border-top-color: #1e3c72 !important;
    }
    
    /* Selectbox */
    .stSelectbox > div > div {
        border-radius: 10px;
    }
    
    .stSelectbox [data-baseweb="select"] {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Decorative header
st.markdown('<div class="decoration">🚗💨</div>', unsafe_allow_html=True)

# Title and description
st.title("Fuel Efficiency Prediction System")
st.markdown('<p class="subtitle">✨ Discover your vehicle\'s fuel economy with AI-powered predictions ✨</p>', unsafe_allow_html=True)

# Create two columns for better layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("⚙️ Engine Specifications")
    cylinders = st.number_input(
        "Number of Cylinders",
        min_value=3,
        max_value=8,
        value=4,
        step=1,
        help="🔧 Typical range: 3-8 cylinders"
    )
    
    displacement = st.number_input(
        "Displacement (cu. inches)",
        min_value=50,
        max_value=500,
        value=150,
        step=10,
        help="📏 Engine displacement in cubic inches"
    )
    
    horsepower = st.number_input(
        "Horsepower",
        min_value=40,
        max_value=250,
        value=90,
        step=5,
        help="💪 Engine power output"
    )

with col2:
    st.subheader("🚙 Vehicle Details")
    weight = st.number_input(
        "Weight (lbs)",
        min_value=1500,
        max_value=5000,
        value=2500,
        step=100,
        help="⚖️ Vehicle weight in pounds"
    )
    
    acceleration = st.number_input(
        "Acceleration (0-60 mph in seconds)",
        min_value=8.0,
        max_value=25.0,
        value=15.0,
        step=0.5,
        help="🏎️ Time to accelerate from 0 to 60 mph"
    )
    
    model_year = st.number_input(
        "Model Year",
        min_value=70,
        max_value=82,
        value=80,
        step=1,
        help="📅 Year format: 70 = 1970, 82 = 1982"
    )

# Origin selection with radio buttons
st.subheader("🌍 Origin")
origin = st.radio(
    "Select vehicle manufacturing origin:",
    ["USA", "Europe", "Japan"],
    horizontal=True,
    help="🗺️ Where was your vehicle manufactured?"
)

# Predict button
if st.button("🔍 Predict Fuel Efficiency"):
    with st.spinner("🔮 Calculating your fuel efficiency..."):
        # Encode origin
        origin_2 = 1 if origin == "Europe" else 0
        origin_3 = 1 if origin == "Japan" else 0
        
        # Prepare input data
        input_data = np.array([[cylinders, displacement, horsepower,
                                weight, acceleration, model_year,
                                origin_2, origin_3]])
        
        # Scale and predict
        input_scaled = scaler.transform(input_data)
        prediction = model.predict(input_scaled)
        mpg = prediction[0]
        
        # Efficiency classification
        if mpg < 15:
            level = "Low Efficiency"
            emoji = "🔴"
            color = "#ef5350"
            bg_color = "#ffebee"
        elif mpg < 25:
            level = "Medium Efficiency"
            emoji = "🟡"
            color = "#ffa726"
            bg_color = "#fff3e0"
        else:
            level = "High Efficiency"
            emoji = "🟢"
            color = "#66bb6a"
            bg_color = "#e8f5e9"
        
        # Display results with animation
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 🎯 Prediction Results")
        
        # Create columns for results
        result_col1, result_col2 = st.columns(2)
        
        with result_col1:
            st.metric(
                label="🚗 Predicted MPG",
                value=f"{mpg:.2f}",
                delta="Miles per Gallon"
            )
        
        with result_col2:
            st.markdown(f"""
            <div class="result-card" style='background: linear-gradient(135deg, {bg_color} 0%, {color}20 100%); border-left: 6px solid {color};'>
                <h2 style='margin: 0; color: {color}; font-size: 1.8rem;'>{emoji} {level}</h2>
                <p style='margin: 0.5rem 0 0 0; color: #666;'>Efficiency Rating</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Additional information
        st.markdown("<br>", unsafe_allow_html=True)
        st.info("""
        **📊 Efficiency Guide:**
        
        🔴 **Low Efficiency (<15 MPG):** Gas guzzler - High fuel consumption  
        🟡 **Medium Efficiency (15-25 MPG):** Average fuel economy  
        🟢 **High Efficiency (>25 MPG):** Fuel efficient - Low fuel consumption
        """)
        
        # Fun fact based on MPG
        if mpg > 25:
            st.success("🌟 Excellent! This vehicle has great fuel economy. You'll save money and help the environment!")
        elif mpg > 15:
            st.warning("⚡ Decent fuel economy. Consider eco-driving techniques to improve efficiency further.")
        else:
            st.error("💡 Low fuel economy. This vehicle consumes more fuel, leading to higher costs.")

# Footer
st.markdown('<div class="footer">💡 Tip: Lighter vehicles with smaller engines typically achieve better fuel efficiency</div>', unsafe_allow_html=True)
