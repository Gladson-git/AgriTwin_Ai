"""
Digital Twin Module for Plant Growth Simulation
"""
import sys
import os
import json
import numpy as np
from datetime import datetime
from pathlib import Path

# Add project root to path
ROOT_DIR = Path(__file__).parent.parent
sys.path.append(str(ROOT_DIR))

from backend.ml_predictor import MLPredictor

class DigitalTwin:
    def __init__(self, crop_type="rice"):
        self.crop_type = crop_type
        self.load_crop_profile()
        self.ml_predictor = MLPredictor(crop_type)
        self.growth_phase = "vegetative"
        self.day_in_phase = 15
        self.history = []
        self.total_days = 0
        
    def load_crop_profile(self):
        """Load crop profile from config"""
        try:
            profile_path = Path(__file__).parent.parent / "config" / "crop_profiles" / f"{self.crop_type}.json"
            with open(profile_path) as f:
                self.profile = json.load(f)
            print(f"✅ Loaded crop profile for {self.crop_type}")
        except Exception as e:
            print(f"⚠️ Using default crop profile: {e}")
            self.profile = {
                "crop": self.crop_type.capitalize(),
                "ideal_moisture": 70,
                "ideal_temperature": 25,
                "ideal_ph": 6.5,
                "growth_duration_days": 120,
                "phases": {
                    "germination": {"duration": 10, "ideal_moisture": 75, "ideal_temp": 25, "ideal_ph": 6.5},
                    "seedling": {"duration": 15, "ideal_moisture": 72, "ideal_temp": 24, "ideal_ph": 6.5},
                    "vegetative": {"duration": 30, "ideal_moisture": 70, "ideal_temp": 25, "ideal_ph": 6.3},
                    "reproductive": {"duration": 25, "ideal_moisture": 68, "ideal_temp": 26, "ideal_ph": 6.2},
                    "maturation": {"duration": 20, "ideal_moisture": 65, "ideal_temp": 24, "ideal_ph": 6.0},
                    "harvest": {"duration": 5, "ideal_moisture": 60, "ideal_temp": 23, "ideal_ph": 6.0}
                }
            }
    
    def process(self, sensor_data):
        """Process sensor data with ML predictions"""
        # Get basic actions
        actions = self.get_basic_actions(sensor_data)
        
        # Get ML predictions
        ml_pred = self.ml_predictor.predict_plant_health(
            sensor_data, 
            self.growth_phase, 
            self.day_in_phase
        )
        
        # Get optimal actions from ML (if confidence is high)
        if ml_pred and ml_pred.get('confidence', 0) > 70:
            optimal_actions = self.ml_predictor.get_optimal_actions(
                sensor_data, 
                self.growth_phase
            )
            if optimal_actions:
                # Merge with basic actions, preferring ML suggestions
                actions.update(optimal_actions)
        
        # Track history
        self.history.append({
            'timestamp': datetime.now(),
            'sensor': sensor_data.copy(),
            'actions': actions.copy(),
            'predictions': ml_pred.copy() if ml_pred else None
        })
        
        # Update phase
        self.total_days += 1
        self.day_in_phase += 1
        self.update_growth_phase()
        
        return {
            'actions': actions,
            'predictions': ml_pred,
            'phase': self.growth_phase,
            'day_in_phase': self.day_in_phase
        }
    
    def get_basic_actions(self, sensor_data):
        """Basic rule-based actions"""
        actions = {}
        
        # Get phase-specific ideal values
        phase_data = self.profile['phases'].get(self.growth_phase, {})
        ideal_moisture = phase_data.get('ideal_moisture', self.profile.get('ideal_moisture', 70))
        ideal_temp = phase_data.get('ideal_temp', self.profile.get('ideal_temperature', 25))
        ideal_ph = phase_data.get('ideal_ph', self.profile.get('ideal_ph', 6.5))
        
        # Water pump
        if sensor_data["moisture"] < ideal_moisture - 5:
            actions["water_pump"] = "ON"
        else:
            actions["water_pump"] = "OFF"
            
        # Heater
        if sensor_data["temperature"] < ideal_temp - 2:
            actions["heater"] = "ON"
        else:
            actions["heater"] = "OFF"
            
        # pH correction
        if sensor_data["ph"] < ideal_ph - 0.3:
            actions["ph_corrector"] = "ADD_BASE"
        elif sensor_data["ph"] > ideal_ph + 0.3:
            actions["ph_corrector"] = "ADD_ACID"
        else:
            actions["ph_corrector"] = "OK"
            
        return actions
    
    def update_growth_phase(self):
        """Update growth phase based on days"""
        phases = list(self.profile['phases'].keys())
        phase_durations = [self.profile['phases'][phase]['duration'] for phase in phases]
        
        # Calculate current phase
        days_accumulated = 0
        for i, (phase, duration) in enumerate(zip(phases, phase_durations)):
            if self.total_days < days_accumulated + duration:
                if self.growth_phase != phase:
                    self.growth_phase = phase
                    self.day_in_phase = self.total_days - days_accumulated
                break
            days_accumulated += duration
    
    def get_growth_summary(self):
        """Get summary of growth progress"""
        if not self.history:
            return None
            
        recent = self.history[-10:]
        valid_predictions = [h['predictions']['plant_health'] for h in recent if h['predictions'] and 'plant_health' in h['predictions']]
        
        avg_health = np.mean(valid_predictions) if valid_predictions else 70
        
        # Calculate days until harvest
        total_duration = sum(self.profile['phases'][phase]['duration'] for phase in self.profile['phases'])
        days_remaining = max(0, total_duration - self.total_days)
        
        return {
            'current_phase': self.growth_phase,
            'day_in_phase': self.day_in_phase,
            'average_health': round(float(avg_health), 2),
            'total_days': self.total_days,
            'days_remaining': days_remaining,
            'progress_percentage': round((self.total_days / total_duration) * 100, 1),
            'yield_prediction': self.history[-1]['predictions']['yield_potential'] if self.history[-1]['predictions'] else 0
        }