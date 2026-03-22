"""
Ultra-Modern AI Digital Twin Dashboard V2 - FULLY FIXED
Features: Dark/Light mode, Weather, Alerts, Export, Growth Visualization
"""
import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time
import numpy as np
import base64
import json
import os

# Page config
st.set_page_config(
    page_title="AI Digital Twin | Smart Agriculture",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Better Font Rendering
st.markdown("""
<style>
html, body, [class*="css"] {
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# ============================================================================
# CUSTOM CSS FOR MODERN DESIGN - WITH ALL FIXES APPLIED
# ============================================================================
def load_css(theme):
    """Load CSS based on theme"""
    if theme == "dark":
        return """
        <style>
            /* Modern Fonts */
            @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');
            
            * {
                font-family: 'Space Grotesk', sans-serif;
            }
            
            /* Dark Theme */
            .stApp {
                background: linear-gradient(135deg, #0B0F1C 0%, #1A1F2E 100%);
            }
            
            /* Main heading - FIXED: Removed blur, solid color */
            h1 {
                color: #FFFFFF !important;
                font-size: 3rem !important;
                font-weight: 700 !important;
                text-shadow: 0 0 10px rgba(100, 255, 218, 0.25) !important;
                letter-spacing: -0.5px !important;
            }
            
            /* Gradient text - FIXED: Removed blur effect */
            .gradient-text {
                color: #64ffda !important;
                font-weight: 800;
                font-size: 3rem !important;
                letter-spacing: -0.5px !important;
                text-shadow: 0 0 10px rgba(100,255,218,0.25);
                margin-bottom: 0 !important;
            }
            
            /* Headers - FIXED: Brighter */
            h2, h3, h4 {
                color: #FFFFFF !important;
                font-weight: 700 !important;
            }
            
            /* Subtitle */
            .stMarkdown p {
                color: #E0E0E0 !important;
                font-size: 1.1rem !important;
            }
            
            /* Date/time display */
            .date-display {
                color: #64ffda !important;
                font-size: 1.2rem !important;
                font-weight: 600 !important;
                text-align: right;
                background: rgba(100, 255, 218, 0.1);
                padding: 10px 20px;
                border-radius: 30px;
                border: 1px solid rgba(100, 255, 218, 0.3);
                backdrop-filter: blur(5px);
                display: inline-block;
                float: right;
            }
            
            /* Glass morphism cards */
            .glass-card {
                background: rgba(20, 30, 45, 0.8);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(100, 255, 218, 0.2);
                border-radius: 24px;
                padding: 24px;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
                transition: transform 0.3s ease, box-shadow 0.3s ease;
                margin: 10px 0;
            }
            
            .glass-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 12px 48px rgba(100, 255, 218, 0.2);
                border-color: rgba(100, 255, 218, 0.5);
            }
            
            /* Glass card text - FIXED: Brighter */
            .glass-card p, .glass-card div {
                color: #F5F7FA !important;
            }
            
            .glass-card h3 {
                color: #FFFFFF !important;
                font-size: 1.5rem;
                margin-top: 0;
            }
            
            /* Modern metric cards */
            .metric-container {
                background: rgba(30, 40, 60, 0.8);
                backdrop-filter: blur(10px);
                border-radius: 20px;
                padding: 25px 20px;
                border: 1px solid rgba(100, 255, 218, 0.2);
                text-align: center;
                box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
                height: 100%;
            }
            
            .metric-value {
                font-size: 48px;
                font-weight: 800;
                background: linear-gradient(135deg, #64ffda, #00b0ff);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                line-height: 1.2;
                text-shadow: 0 0 20px rgba(100, 255, 218, 0.3);
            }
            
            .metric-label {
                font-size: 16px;
                color: #a0b0c0 !important;
                text-transform: uppercase;
                letter-spacing: 2px;
                margin-top: 8px;
                font-weight: 500;
            }
            
            /* Status badges */
            .badge {
                display: inline-block;
                padding: 6px 16px;
                border-radius: 30px;
                font-size: 13px;
                font-weight: 700;
                letter-spacing: 0.5px;
                text-transform: uppercase;
            }
            
            .badge-success {
                background: rgba(0, 255, 128, 0.2);
                color: #64ffda !important;
                border: 1px solid #64ffda;
                text-shadow: 0 0 10px rgba(100, 255, 218, 0.5);
            }
            
            .badge-warning {
                background: rgba(255, 170, 0, 0.2);
                color: #ffaa00 !important;
                border: 1px solid #ffaa00;
                text-shadow: 0 0 10px rgba(255, 170, 0, 0.5);
            }
            
            .badge-danger {
                background: rgba(255, 70, 70, 0.2);
                color: #ff8a8a !important;
                border: 1px solid #ff4646;
                text-shadow: 0 0 10px rgba(255, 70, 70, 0.5);
            }
            
            /* Progress bar */
            .progress-container {
                width: 100%;
                height: 8px;
                background: rgba(255, 255, 255, 0.1);
                border-radius: 10px;
                overflow: hidden;
                margin: 15px 0;
            }
            
            .progress-bar {
                height: 100%;
                background: linear-gradient(90deg, #64ffda, #00b0ff, #64ffda);
                border-radius: 10px;
                transition: width 0.5s ease;
                position: relative;
                overflow: hidden;
            }
            
            .progress-bar::after {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
                animation: shimmer 2s infinite;
            }
            
            @keyframes shimmer {
                0% { transform: translateX(-100%); }
                100% { transform: translateX(100%); }
            }
            
            /* Weather card */
            .weather-card {
                background: linear-gradient(135deg, #1a2f3a, #0f2630);
                border-radius: 24px;
                padding: 25px;
                border: 1px solid rgba(100, 255, 218, 0.3);
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
                margin: 20px 0;
            }
            
            .weather-temp {
                font-size: 42px;
                font-weight: 800;
                color: #64ffda !important;
                text-shadow: 0 0 20px rgba(100, 255, 218, 0.5);
                line-height: 1.2;
            }
            
            .weather-icon {
                font-size: 56px;
                filter: drop-shadow(0 0 10px rgba(100, 255, 218, 0.5));
            }
            
            .weather-stats {
                display: flex;
                gap: 20px;
                margin-top: 10px;
                color: #F5F7FA;
            }
            
            .weather-stats div {
                background: rgba(255,255,255,0.05);
                padding: 8px 15px;
                border-radius: 20px;
                border: 1px solid rgba(100,255,218,0.2);
            }
            
            /* Forecast container */
            .forecast-container {
                display: flex;
                justify-content: space-between;
                gap: 10px;
                margin-top: 20px;
            }
            
            .forecast-item {
                text-align: center;
                background: rgba(255,255,255,0.05);
                padding: 15px;
                border-radius: 15px;
                flex: 1;
                border: 1px solid rgba(100,255,218,0.2);
            }
            
            .forecast-day {
                color: #8892b0;
                font-size: 12px;
                text-transform: uppercase;
                letter-spacing: 1px;
                margin-bottom: 5px;
            }
            
            .forecast-icon {
                font-size: 24px;
                margin: 5px 0;
            }
            
            .forecast-temp {
                font-size: 18px;
                font-weight: 600;
                color: #64ffda;
            }
            
            /* Alert animations */
            @keyframes pulse {
                0% { box-shadow: 0 0 0 0 rgba(255, 70, 70, 0.7); }
                70% { box-shadow: 0 0 0 15px rgba(255, 70, 70, 0); }
                100% { box-shadow: 0 0 0 0 rgba(255, 70, 70, 0); }
            }
            
            .alert-critical {
                animation: pulse 2s infinite;
                background: rgba(255, 70, 70, 0.15);
                border: 1px solid #ff4646;
                border-radius: 12px;
                padding: 15px;
                margin: 10px 0;
                color: #ff8a8a !important;
            }
            
            /* Custom divider */
            .custom-divider {
                height: 2px;
                background: linear-gradient(90deg, transparent, #64ffda, #00b0ff, #ffffff, #64ffda, transparent);
                margin: 30px 0;
                opacity: 0.8;
            }
            
            /* Hide Streamlit branding */
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            
            /* Button styling */
            .stButton > button {
                background: linear-gradient(135deg, #64ffda, #00b0ff);
                color: #0B0F1C !important;
                border: none;
                border-radius: 30px;
                padding: 10px 24px;
                font-weight: 700;
                font-size: 16px;
                transition: all 0.3s ease;
                border: 1px solid rgba(255,255,255,0.2);
            }
            
            .stButton > button:hover {
                transform: translateY(-2px);
                box-shadow: 0 10px 30px rgba(100, 255, 218, 0.4);
                color: #000000 !important;
            }
            
            /* Sidebar styling */
            [data-testid="stSidebar"] {
                background: rgba(10, 20, 30, 0.95);
                backdrop-filter: blur(10px);
                border-right: 1px solid rgba(100, 255, 218, 0.2);
            }
            
            [data-testid="stSidebar"] .stMarkdown {
                color: #FFFFFF !important;
            }
            
            [data-testid="stSidebar"] h2 {
                color: #64ffda !important;
            }
            
            /* Select box styling */
            .stSelectbox > div > div {
                background: rgba(30, 40, 60, 0.9);
                border: 1px solid rgba(100, 255, 218, 0.3);
                border-radius: 12px;
                color: #FFFFFF !important;
            }
            
            /* Metric text */
            [data-testid="stMetricValue"] {
                color: #64ffda !important;
                font-size: 2rem !important;
                font-weight: 800 !important;
            }
            
            [data-testid="stMetricLabel"] {
                color: #a0b0c0 !important;
                font-size: 1rem !important;
                font-weight: 600 !important;
            }
            
            /* Download link styling */
            .download-link {
                display: inline-block;
                background: linear-gradient(135deg, #64ffda, #00b0ff);
                color: #0B0F1C !important;
                padding: 12px 24px;
                border-radius: 30px;
                font-weight: 700;
                text-align: center;
                width: 100%;
                border: 1px solid rgba(255,255,255,0.2);
                transition: all 0.3s ease;
                text-decoration: none;
            }
            
            .download-link:hover {
                transform: translateY(-2px);
                box-shadow: 0 10px 30px rgba(100, 255, 218, 0.4);
                text-decoration: none;
                color: #000000 !important;
            }
            
            /* Success/Error messages */
            .stAlert {
                background: rgba(30, 40, 60, 0.9) !important;
                color: #FFFFFF !important;
                border: 1px solid rgba(100, 255, 218, 0.3) !important;
            }
        </style>
        """
    else:
        return """
        <style>
            /* Light Theme */
            @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');
            
            * {
                font-family: 'Space Grotesk', sans-serif;
            }
            
            .stApp {
                background: linear-gradient(135deg, #F5F9FF 0%, #E8F0FE 100%);
            }
            
            h1 {
                color: #0B0F1C !important;
                font-size: 3rem !important;
                font-weight: 700 !important;
            }
            
            .glass-card {
                background: rgba(255, 255, 255, 0.7);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(0, 0, 0, 0.1);
                border-radius: 24px;
                padding: 24px;
                box-shadow: 0 8px 32px rgba(0, 0, 0, 0.05);
            }
            
            .metric-value {
                font-size: 48px;
                font-weight: 700;
                background: linear-gradient(135deg, #0066cc, #00cc99);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            
            .metric-label {
                font-size: 16px;
                color: #4a5568 !important;
                text-transform: uppercase;
                letter-spacing: 2px;
            }
            
            .weather-card {
                background: linear-gradient(135deg, #e6f0fa, #d4e4f5);
                border-radius: 24px;
                padding: 25px;
                border: 1px solid rgba(0,0,0,0.1);
            }
            
            .weather-temp {
                color: #0066cc !important;
                font-size: 42px;
                font-weight: 800;
            }
            
            .date-display {
                color: #0066cc !important;
                background: rgba(0, 102, 204, 0.1);
                padding: 10px 20px;
                border-radius: 30px;
                border: 1px solid rgba(0, 102, 204, 0.3);
                display: inline-block;
                float: right;
            }
            /* Progress bar */
.progress-container {
    width: 100%;
    height: 8px;
    background: rgba(0, 0, 0, 0.1);  /* Darker background for light mode */
    border-radius: 10px;
    overflow: hidden;
    margin: 15px 0;
    border: 1px solid rgba(0,0,0,0.05);
}

.progress-bar {
    height: 100%;
    background: linear-gradient(90deg, #0066cc, #00cc99, #0066cc);  /* Darker gradient for light mode */
    border-radius: 10px;
    transition: width 0.5s ease;
    position: relative;
    overflow: hidden;
    box-shadow: 0 0 10px rgba(0,102,204,0.3);  /* Subtle glow */
}
/* Growth stage text - Light mode */
.glass-card div[style*="font-size:28px"] {
    color: #0066cc !important;  /* Dark blue for better visibility */
}

.glass-card span[style*="color:#8892b0"] {
    color: #4a5568 !important;  /* Darker gray for light mode */
}

/* Phase progress text */
.glass-card span[style*="color:#64ffda"] {
    color: #0066cc !important;  /* Change from cyan to dark blue */
}
        </style>
        """

# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================
def init_session_state():
    """Initialize all session state variables"""
    if 'theme' not in st.session_state:
        st.session_state.theme = "dark"
    if 'sensor_history' not in st.session_state:
        st.session_state.sensor_history = []
    if 'alerts' not in st.session_state:
        st.session_state.alerts = []
    if 'sound_enabled' not in st.session_state:
        st.session_state.sound_enabled = True
    if 'alert_thresholds' not in st.session_state:
        st.session_state.alert_thresholds = {
            'moisture_min': 30,
            'moisture_max': 80,
            'temp_min': 15,
            'temp_max': 35,
            'ph_min': 5.5,
            'ph_max': 7.5
        }
    if 'weather_data' not in st.session_state:
        st.session_state.weather_data = generate_weather_data()
    if 'last_alert_time' not in st.session_state:
        st.session_state.last_alert_time = datetime.now()

def generate_weather_data():
    """Generate simulated weather data"""
    weather_conditions = ['☀️ Sunny', '⛅ Partly Cloudy', '☁️ Cloudy', '🌧️ Rainy', '⛈️ Stormy']
    return {
        'temperature': np.random.randint(18, 32),
        'condition': np.random.choice(weather_conditions),
        'humidity': np.random.randint(40, 90),
        'wind_speed': np.random.randint(5, 25),
        'rain_chance': np.random.randint(0, 100),
        'forecast': [
            {'day': 'Today', 'temp': np.random.randint(20, 30), 'condition': np.random.choice(weather_conditions)},
            {'day': 'Tomorrow', 'temp': np.random.randint(18, 28), 'condition': np.random.choice(weather_conditions)},
            {'day': 'Day 3', 'temp': np.random.randint(19, 29), 'condition': np.random.choice(weather_conditions)},
        ]
    }

# ============================================================================
# ALERT SYSTEM
# ============================================================================
def check_alerts(sensor_data):
    """Check sensor data against thresholds and generate alerts"""
    alerts = []
    thresholds = st.session_state.alert_thresholds
    
    # Check moisture
    if sensor_data['moisture'] < thresholds['moisture_min']:
        alerts.append({
            'level': 'critical',
            'message': f"⚠️ CRITICAL: Soil moisture critically low ({sensor_data['moisture']}%)",
            'timestamp': datetime.now()
        })
    elif sensor_data['moisture'] > thresholds['moisture_max']:
        alerts.append({
            'level': 'warning',
            'message': f"⚠️ WARNING: Soil moisture too high ({sensor_data['moisture']}%)",
            'timestamp': datetime.now()
        })
    
    # Check temperature
    if sensor_data['temperature'] < thresholds['temp_min']:
        alerts.append({
            'level': 'critical',
            'message': f"❄️ CRITICAL: Temperature too low ({sensor_data['temperature']}°C)",
            'timestamp': datetime.now()
        })
    elif sensor_data['temperature'] > thresholds['temp_max']:
        alerts.append({
            'level': 'critical',
            'message': f"🔥 CRITICAL: Temperature too high ({sensor_data['temperature']}°C)",
            'timestamp': datetime.now()
        })
    
    # Check pH
    if sensor_data['ph'] < thresholds['ph_min']:
        alerts.append({
            'level': 'warning',
            'message': f"🧪 WARNING: Soil too acidic ({sensor_data['ph']})",
            'timestamp': datetime.now()
        })
    elif sensor_data['ph'] > thresholds['ph_max']:
        alerts.append({
            'level': 'warning',
            'message': f"🧪 WARNING: Soil too alkaline ({sensor_data['ph']})",
            'timestamp': datetime.now()
        })
    
    return alerts

# ============================================================================
# EXPORT FUNCTIONALITY
# ============================================================================
def get_csv_download_link(df, filename="farm_data.csv"):
    """Generate a download link for dataframe as CSV"""
    csv = df.to_csv(index=False)
    b64 = base64.b64encode(csv.encode()).decode()
    href = f'<a href="data:file/csv;base64,{b64}" download="{filename}" class="download-link">📥 Download CSV</a>'
    return href

def export_json(data, filename="farm_data.json"):
    """Export data as JSON"""
    json_str = json.dumps(data, default=str, indent=2)
    b64 = base64.b64encode(json_str.encode()).decode()
    href = f'<a href="data:file/json;base64,{b64}" download="{filename}" class="download-link">📥 Download JSON</a>'
    return href

# ============================================================================
# UI COMPONENTS - FIXED VERSIONS
# ============================================================================
def render_weather_widget():
    """Render weather forecast widget"""
    weather = st.session_state.weather_data
    
    # Map condition to icon
    icon_map = {
        '☀️ Sunny': '☀️',
        '⛅ Partly Cloudy': '⛅',
        '☁️ Cloudy': '☁️',
        '🌧️ Rainy': '🌧️',
        '⛈️ Stormy': '⛈️'
    }
    
    icon = icon_map.get(weather['condition'], '☀️')
    
    st.markdown(f"""
    <div class="weather-card">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <div>
                <div style="color: #8892b0; font-size: 14px; text-transform: uppercase; letter-spacing: 1px;">CURRENT WEATHER</div>
                <div class="weather-temp">{weather['temperature']}°C</div>
                <div style="font-size: 18px; margin: 10px 0;">{weather['condition']}</div>
            </div>
            <div class="weather-icon">{icon}</div>
        </div>
        <div class="weather-stats">
            <div>💧 Humidity: {weather['humidity']}%</div>
            <div>💨 Wind: {weather['wind_speed']} km/h</div>
            <div>🌧️ Rain: {weather['rain_chance']}%</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Use Streamlit columns for forecast
    st.markdown("<h4 style='color: #64ffda; margin-top: 20px;'>3-Day Forecast</h4>", unsafe_allow_html=True)
    cols = st.columns(3)
    
    for i, col in enumerate(cols):
        with col:
            f = weather['forecast'][i]
            f_icon = icon_map.get(f['condition'], '☀️')
            st.markdown(f"""
            <div style="text-align: center; background: rgba(255,255,255,0.05); padding: 15px; border-radius: 15px; border: 1px solid rgba(100,255,218,0.2);">
                <div style="color: #8892b0; font-size: 12px; text-transform: uppercase;">{f['day']}</div>
                <div style="font-size: 24px; margin: 5px 0;">{f_icon}</div>
                <div style="font-size: 18px; font-weight: 600; color: #64ffda;">{f['temp']}°C</div>
            </div>
            """, unsafe_allow_html=True)

# ============================================================================
# FIXED GROWTH VISUALIZATION FUNCTION
# ============================================================================
def render_growth_visualization(phase, day_in_phase):
    """Render crop growth visualization with progress bar - FIXED VERSION"""
    phases = ['Germination', 'Seedling', 'Vegetative', 'Reproductive', 'Maturation', 'Harvest']
    phase_durations = [10, 15, 30, 25, 20, 5]
    phase_emojis = ['🌰', '🌿', '🌱', '🌾', '🌽', '🍚']

    phase_title = phase.title() if phase.title() in phases else 'Vegetative'
    current_idx = phases.index(phase_title)

    total_days = sum(phase_durations)
    days_passed = sum(phase_durations[:current_idx]) + day_in_phase

    overall_progress = min((days_passed / total_days) * 100, 100)
    phase_progress = min((day_in_phase / phase_durations[current_idx]) * 100, 100)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)

    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown(f"""
        <h3>🌱 Growth Stage</h3>
        <div style="font-size:28px; font-weight:700; color:#64ffda">
        {phase_title}
        </div>
        <div style="color:#8892b0">
        Day {day_in_phase} of {phase_durations[current_idx]}
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="font-size:60px; text-align:right">
        {phase_emojis[current_idx]}
        </div>
        """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="margin-top:20px">
        <div style="display:flex; justify-content:space-between">
            <span style="color:#8892b0">Phase Progress</span>
            <span style="color:#64ffda">{phase_progress:.1f}%</span>
        </div>
        <div class="progress-container">
            <div class="progress-bar" style="width:{phase_progress}%"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="margin-top:20px">
        <div style="display:flex; justify-content:space-between">
            <span style="color:#8892b0">Overall Growth</span>
            <span style="color:#64ffda">{overall_progress:.1f}%</span>
        </div>
        <div class="progress-container">
            <div class="progress-bar" style="width:{overall_progress}%"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

def render_alert_center():
    """Render alert center in sidebar"""
    st.sidebar.markdown("## 🚨 Alert Center")
    
    if st.session_state.alerts:
        for alert in st.session_state.alerts[-5:]:
            time_diff = (datetime.now() - alert['timestamp']).seconds
            time_ago = f"{time_diff}s ago" if time_diff < 60 else f"{time_diff//60}m ago"
            
            if alert['level'] == 'critical':
                st.sidebar.error(f"{alert['message']} ({time_ago})")
            else:
                st.sidebar.warning(f"{alert['message']} ({time_ago})")
    else:
        st.sidebar.success("✅ No active alerts")

def render_threshold_settings():
    """Render threshold settings in sidebar"""
    with st.sidebar.expander("⚙️ Alert Thresholds", expanded=False):
        st.session_state.alert_thresholds['moisture_min'] = st.slider(
            "Min Moisture %", 0, 50, st.session_state.alert_thresholds['moisture_min']
        )
        st.session_state.alert_thresholds['moisture_max'] = st.slider(
            "Max Moisture %", 50, 100, st.session_state.alert_thresholds['moisture_max']
        )
        st.session_state.alert_thresholds['temp_min'] = st.slider(
            "Min Temperature °C", 0, 20, st.session_state.alert_thresholds['temp_min']
        )
        st.session_state.alert_thresholds['temp_max'] = st.slider(
            "Max Temperature °C", 20, 50, st.session_state.alert_thresholds['temp_max']
        )
        st.session_state.alert_thresholds['ph_min'] = st.slider(
            "Min pH", 4.0, 6.0, st.session_state.alert_thresholds['ph_min'], 0.1
        )
        st.session_state.alert_thresholds['ph_max'] = st.slider(
            "Max pH", 6.0, 8.5, st.session_state.alert_thresholds['ph_max'], 0.1
        )

# ============================================================================
# MAIN DASHBOARD
# ============================================================================
def main():
    # Initialize session state
    init_session_state()
    
    # Apply theme CSS
    st.markdown(load_css(st.session_state.theme), unsafe_allow_html=True)
    
    # ========================================================================
    # SIDEBAR
    # ========================================================================
    with st.sidebar:
        st.markdown("## 🌱 **AI DIGITAL TWIN**")
        st.markdown("*Smart Agriculture v2.0*")
        
        st.divider()
        
        # Theme toggle
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🌙 Dark", use_container_width=True):
                st.session_state.theme = "dark"
                st.rerun()
        with col2:
            if st.button("☀️ Light", use_container_width=True):
                st.session_state.theme = "light"
                st.rerun()
        
        st.divider()
        
        # Sound toggle
        st.session_state.sound_enabled = st.toggle("🔊 Sound Alerts", st.session_state.sound_enabled)
        
        # Crop selection
        st.markdown("### 🌾 Crop Selection")
        crop = st.selectbox(
            "Select Crop",
            ["rice", "wheat", "corn"],
            index=0,
            label_visibility="collapsed"
        )
        
        if st.button("🔄 Switch Crop", use_container_width=True):
            with st.spinner("Switching..."):
                try:
                    response = requests.post(
                        f"http://127.0.0.1:8000/crop/select/{crop}",
                        timeout=2
                    )
                    if response.status_code == 200:
                        st.success(f"✅ Switched to {crop}")
                        st.session_state.sensor_history = []
                except:
                    st.error("❌ Backend not connected")
        
        st.divider()
        
        # Threshold settings
        render_threshold_settings()
        
        st.divider()
        
        # Connection status
        st.markdown("### 🔌 Connection")
        try:
            response = requests.get("http://127.0.0.1:8000/", timeout=1)
            if response.status_code == 200:
                st.success("✅ Backend Connected")
            else:
                st.error("❌ Backend Error")
        except:
            st.error("❌ Backend Offline")
            st.code("uvicorn backend.main_api_v2:app --reload")
        
        # Alert center
        render_alert_center()
    
    # ========================================================================
    # MAIN CONTENT
    # ========================================================================
    
    # Header
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("<h1 class='gradient-text'>AI Digital Twin Agriculture</h1>", unsafe_allow_html=True)
        st.markdown("*Real-time monitoring • ML predictions • Smart alerts*")
    with col2:
        st.markdown(f"<div class='date-display'>{datetime.now().strftime('%Y-%m-%d<br>%H:%M:%S')}</div>", unsafe_allow_html=True)
    
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    
    # Weather widget
    render_weather_widget()
    
    st.markdown('<br>', unsafe_allow_html=True)
    
    # ========================================================================
    # LIVE DATA METRICS
    # ========================================================================
    try:
        response = requests.get("http://127.0.0.1:8000/latest", timeout=2)
        
        if response.status_code == 200:
            data = response.json()
            sensor = data['sensor']
            actions = data['actions']
            predictions = data.get('predictions', {})
            
            # Check for alerts
            new_alerts = check_alerts(sensor)
            if new_alerts:
                st.session_state.alerts.extend(new_alerts)
                st.session_state.alerts = st.session_state.alerts[-20:]
            
            # Metrics Row
            col1, col2, col3, col4 = st.columns(4)
            
            # Determine status
            moisture_status = 'badge-success' if 40 < sensor['moisture'] < 70 else 'badge-warning' if 30 < sensor['moisture'] < 80 else 'badge-danger'
            moisture_text = 'Optimal' if 40 < sensor['moisture'] < 70 else 'Warning' if 30 < sensor['moisture'] < 80 else 'Critical'
            
            temp_status = 'badge-success' if 20 < sensor['temperature'] < 30 else 'badge-warning' if 15 < sensor['temperature'] < 35 else 'badge-danger'
            temp_text = 'Optimal' if 20 < sensor['temperature'] < 30 else 'Warning' if 15 < sensor['temperature'] < 35 else 'Critical'
            
            ph_status = 'badge-success' if 6.0 < sensor['ph'] < 7.0 else 'badge-warning' if 5.5 < sensor['ph'] < 7.5 else 'badge-danger'
            ph_text = 'Optimal' if 6.0 < sensor['ph'] < 7.0 else 'Warning' if 5.5 < sensor['ph'] < 7.5 else 'Critical'
            
            with col1:
                st.markdown(f"""
                <div class="metric-container">
                    <div class="metric-value">{sensor['moisture']}%</div>
                    <div class="metric-label">SOIL MOISTURE</div>
                    <div style="margin-top: 10px;">
                        <span class="badge {moisture_status}">{moisture_text}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="metric-container">
                    <div class="metric-value">{sensor['temperature']}°C</div>
                    <div class="metric-label">TEMPERATURE</div>
                    <div style="margin-top: 10px;">
                        <span class="badge {temp_status}">{temp_text}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                st.markdown(f"""
                <div class="metric-container">
                    <div class="metric-value">{sensor['ph']}</div>
                    <div class="metric-label">PH LEVEL</div>
                    <div style="margin-top: 10px;">
                        <span class="badge {ph_status}">{ph_text}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col4:
                if predictions:
                    health = predictions.get('plant_health', 0)
                    health_status = 'badge-success' if health > 80 else 'badge-warning' if health > 60 else 'badge-danger'
                    health_text = 'Excellent' if health > 80 else 'Good' if health > 60 else 'Poor'
                    st.markdown(f"""
                    <div class="metric-container">
                        <div class="metric-value">{health:.1f}%</div>
                        <div class="metric-label">PLANT HEALTH</div>
                        <div style="margin-top: 10px;">
                            <span class="badge {health_status}">{health_text}</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="metric-container">
                        <div class="metric-value">--</div>
                        <div class="metric-label">PLANT HEALTH</div>
                        <div style="margin-top: 10px;">
                            <span class="badge badge-warning">No Data</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            
            # Update history
            st.session_state.sensor_history.append({
                'timestamp': datetime.now(),
                'moisture': sensor['moisture'],
                'temperature': sensor['temperature'],
                'ph': sensor['ph'],
                'health': predictions.get('plant_health', 0) if predictions else 0,
                'pump': actions['water_pump'],
                'heater': actions['heater'],
                'ph_action': actions['ph_corrector']
            })
            
            if len(st.session_state.sensor_history) > 100:
                st.session_state.sensor_history = st.session_state.sensor_history[-100:]
            
            st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
            
            # Growth visualization - USING FIXED FUNCTION
            render_growth_visualization(data['growth_phase'], data['day_in_phase'])
            
            st.markdown('<br>', unsafe_allow_html=True)
            
            # AI Actions
            st.markdown("<h2>🤖 AI Autonomous Actions</h2>", unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown(f"""
                <div class="glass-card" style="text-align: center;">
                    <div style="font-size: 48px;">💧</div>
                    <div style="font-size: 20px; margin: 10px 0; font-weight: 600;">Water Pump</div>
                    <div style="font-size: 36px; font-weight: 800; color: {'#64ffda' if actions['water_pump'] == 'ON' else '#ff4646'};">{actions['water_pump']}</div>
                    <div style="color: #8892b0; margin-top: 10px;">{'Soil moisture low' if actions['water_pump'] == 'ON' else 'Moisture optimal'}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown(f"""
                <div class="glass-card" style="text-align: center;">
                    <div style="font-size: 48px;">🔥</div>
                    <div style="font-size: 20px; margin: 10px 0; font-weight: 600;">Heater</div>
                    <div style="font-size: 36px; font-weight: 800; color: {'#64ffda' if actions['heater'] == 'ON' else '#ff4646'};">{actions['heater']}</div>
                    <div style="color: #8892b0; margin-top: 10px;">{'Temperature low' if actions['heater'] == 'ON' else 'Temperature optimal'}</div>
                </div>
                """, unsafe_allow_html=True)
            
            with col3:
                status_text = 'ACTIVE' if actions['ph_corrector'] != 'OK' else 'STANDBY'
                st.markdown(f"""
                <div class="glass-card" style="text-align: center;">
                    <div style="font-size: 48px;">🧪</div>
                    <div style="font-size: 20px; margin: 10px 0; font-weight: 600;">pH Corrector</div>
                    <div style="font-size: 36px; font-weight: 800; color: {'#64ffda' if actions['ph_corrector'] != 'OK' else '#ff4646'};">{status_text}</div>
                    <div style="color: #8892b0; margin-top: 10px;">{actions['ph_corrector']}</div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
            
            # Charts
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("<h3>📈 Sensor Trends</h3>", unsafe_allow_html=True)
                
                if len(st.session_state.sensor_history) > 1:
                    df = pd.DataFrame(st.session_state.sensor_history)
                    
                    fig = go.Figure()
                    fig.add_trace(go.Scatter(
                        x=df['timestamp'], y=df['moisture'],
                        name='Moisture %', line=dict(color='#64ffda', width=3)
                    ))
                    fig.add_trace(go.Scatter(
                        x=df['timestamp'], y=df['temperature'],
                        name='Temperature °C', line=dict(color='#ffaa00', width=3),
                        yaxis='y2'
                    ))
                    
                    fig.update_layout(
                        height=400,
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font=dict(color='#8892b0'),
                        xaxis=dict(title='Time', gridcolor='rgba(255,255,255,0.1)'),
                        yaxis=dict(title='Moisture %', gridcolor='rgba(255,255,255,0.1)'),
                        yaxis2=dict(title='Temperature °C', overlaying='y', side='right', gridcolor='rgba(255,255,255,0.1)'),
                        hovermode='x unified'
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("<h3>📊 ML Predictions</h3>", unsafe_allow_html=True)
                
                if predictions:
                    fig = go.Figure(go.Indicator(
                        mode="gauge+number",
                        value=predictions.get('confidence', 0),
                        title={'text': "Confidence", 'font': {'color': '#8892b0'}},
                        gauge={
                            'axis': {'range': [0, 100], 'tickcolor': '#8892b0'},
                            'bar': {'color': '#64ffda'},
                            'bgcolor': 'rgba(0,0,0,0)',
                            'steps': [
                                {'range': [0, 40], 'color': 'rgba(255,70,70,0.2)'},
                                {'range': [40, 70], 'color': 'rgba(255,170,0,0.2)'},
                                {'range': [70, 100], 'color': 'rgba(100,255,218,0.2)'}
                            ]
                        }
                    ))
                    
                    fig.update_layout(height=300, paper_bgcolor='rgba(0,0,0,0)')
                    st.plotly_chart(fig, use_container_width=True)
                    
                    m1, m2 = st.columns(2)
                    with m1:
                        st.metric("Growth Rate", f"{predictions.get('growth_rate', 0):.2f}")
                    with m2:
                        st.metric("Yield Potential", f"{predictions.get('yield_potential', 0):.1f} kg")
            
            st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
            
            # Data Export
            st.markdown("<h3>📥 Data Export</h3>", unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if len(st.session_state.sensor_history) > 0:
                    df = pd.DataFrame(st.session_state.sensor_history)
                    st.markdown(get_csv_download_link(df, f"farm_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"), unsafe_allow_html=True)
            
            with col2:
                if len(st.session_state.sensor_history) > 0:
                    data_to_export = {
                        'generated_at': str(datetime.now()),
                        'record_count': len(st.session_state.sensor_history),
                        'data': [
                            {k: str(v) if isinstance(v, datetime) else v 
                             for k, v in record.items()}
                            for record in st.session_state.sensor_history
                        ]
                    }
                    st.markdown(export_json(data_to_export, f"farm_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"), unsafe_allow_html=True)
            
            with col3:
                if st.button("🔄 Refresh Weather", use_container_width=True):
                    st.session_state.weather_data = generate_weather_data()
                    st.rerun()
            
            time.sleep(3)
            st.rerun()
            
    except Exception as e:
        st.error(f"⚠️ Error connecting to backend: {e}")
        st.info("Make sure backend is running: `uvicorn backend.main_api_v2:app --reload`")
        time.sleep(3)
        st.rerun()

if __name__ == "__main__":
    main()