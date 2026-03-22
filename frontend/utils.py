"""
Utility functions for the dashboard
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_sample_data(days=30):
    """Generate sample historical data for testing"""
    dates = [datetime.now() - timedelta(days=x) for x in range(days)]
    dates.reverse()
    
    data = []
    for date in dates:
        data.append({
            'timestamp': date,
            'moisture': random.randint(40, 90),
            'temperature': random.randint(20, 35),
            'ph': round(random.uniform(5.5, 7.5), 2),
            'health': random.randint(70, 95),
            'pump': random.choice(['ON', 'OFF']),
            'heater': random.choice(['ON', 'OFF']),
            'ph_action': random.choice(['ADD_BASE', 'ADD_ACID', 'OK'])
        })
    
    return pd.DataFrame(data)

def calculate_growth_stage(days_since_planting):
    """Calculate growth stage based on days"""
    if days_since_planting < 10:
        return 'Germination', 0
    elif days_since_planting < 25:
        return 'Seedling', 1
    elif days_since_planting < 55:
        return 'Vegetative', 2
    elif days_since_planting < 80:
        return 'Reproductive', 3
    elif days_since_planting < 100:
        return 'Maturation', 4
    else:
        return 'Harvest', 5

def get_health_status(health_value):
    """Get health status based on value"""
    if health_value >= 85:
        return 'Excellent', 'badge-success'
    elif health_value >= 70:
        return 'Good', 'badge-success'
    elif health_value >= 50:
        return 'Fair', 'badge-warning'
    else:
        return 'Poor', 'badge-danger'