"""
ML Predictor Module for Plant Growth Prediction
"""
import sys
import os
import joblib
import numpy as np
import pandas as pd
from pathlib import Path

# Add project root to path
ROOT_DIR = Path(__file__).parent.parent
sys.path.append(str(ROOT_DIR))

class MLPredictor:
    def __init__(self, crop_type="rice"):
        self.crop_type = crop_type
        self.models = None
        self.scaler = None
        self.encoders = None
        self.load_models()
        
    def load_models(self):
        """Load trained models"""
        try:
            # Fix path to models
            base_dir = str(Path(__file__).parent.parent)
            model_path = os.path.join(base_dir, "models", f"{self.crop_type}_models.pkl")
            scaler_path = os.path.join(base_dir, "models", f"{self.crop_type}_scaler.pkl")
            encoder_path = os.path.join(base_dir, "models", f"{self.crop_type}_encoders.pkl")
            
            if os.path.exists(model_path):
                self.models = joblib.load(model_path)
                self.scaler = joblib.load(scaler_path)
                self.encoders = joblib.load(encoder_path)
                print(f"✅ Loaded ML models for {self.crop_type}")
            else:
                print(f"⚠️ No trained models found for {self.crop_type}")
                print(f"   Looked in: {model_path}")
        except Exception as e:
            print(f"❌ Error loading models: {e}")
            self.models = None
            
    def predict_plant_health(self, sensor_data, phase="vegetative", day_in_phase=15):
        """Predict plant health based on current conditions"""
        if not self.models:
            # Return simulated predictions if no models
            return {
                'plant_health': np.random.uniform(60, 95),
                'growth_rate': np.random.uniform(0.5, 1.5),
                'yield_potential': np.random.uniform(40, 90),
                'confidence': np.random.uniform(60, 90)
            }
            
        try:
            # Prepare features
            features = self.prepare_features(sensor_data, phase, day_in_phase)
            
            # Scale features
            features_scaled = self.scaler.transform([features])
            
            # Predict
            health_pred = self.models['health'].predict(features_scaled)[0]
            growth_pred = self.models['growth'].predict(features_scaled)[0]
            yield_pred = self.models['yield'].predict(features_scaled)[0]
            
            return {
                'plant_health': round(float(health_pred), 2),
                'growth_rate': round(float(growth_pred), 3),
                'yield_potential': round(float(yield_pred), 2),
                'confidence': self.calculate_confidence(sensor_data)
            }
        except Exception as e:
            print(f"❌ Prediction error: {e}")
            # Fallback to simulated predictions
            return {
                'plant_health': np.random.uniform(60, 95),
                'growth_rate': np.random.uniform(0.5, 1.5),
                'yield_potential': np.random.uniform(40, 90),
                'confidence': 70
            }
    
    def prepare_features(self, sensor_data, phase, day_in_phase):
        """Prepare feature vector for prediction"""
        try:
            # Encode phase
            if self.encoders and 'phase' in self.encoders:
                phase_encoded = self.encoders['phase'].transform([phase])[0]
            else:
                phase_encoded = 2  # default for vegetative
            
            # Encode actions (default values)
            pump_encoded = 0  # OFF
            heater_encoded = 0  # OFF
            ph_encoded = 1  # OK
            
            if self.encoders:
                if 'pump' in self.encoders:
                    pump_encoded = self.encoders['pump'].transform(['OFF'])[0]
                if 'heater' in self.encoders:
                    heater_encoded = self.encoders['heater'].transform(['OFF'])[0]
                if 'ph_action' in self.encoders:
                    ph_encoded = self.encoders['ph_action'].transform(['OK'])[0]
            
            # Get date features
            from datetime import datetime
            now = datetime.now()
            
            features = [
                sensor_data['moisture'],
                sensor_data['temperature'],
                sensor_data['ph'],
                day_in_phase,
                phase_encoded,
                pump_encoded,
                heater_encoded,
                ph_encoded,
                now.timetuple().tm_yday,  # day of year
                now.month
            ]
            
            return features
        except Exception as e:
            print(f"❌ Feature preparation error: {e}")
            return [70, 25, 6.5, 15, 2, 0, 0, 1, 100, 6]
    
    def calculate_confidence(self, sensor_data):
        """Calculate prediction confidence based on data quality"""
        confidence = 85  # Base confidence
        
        # Reduce confidence if values are extreme
        if sensor_data['moisture'] < 20 or sensor_data['moisture'] > 100:
            confidence -= 15
        if sensor_data['temperature'] < 10 or sensor_data['temperature'] > 40:
            confidence -= 15
        if sensor_data['ph'] < 4 or sensor_data['ph'] > 9:
            confidence -= 15
            
        return max(50, min(100, confidence))
    
    def get_optimal_actions(self, sensor_data, phase="vegetative"):
        """Get optimal actions based on ML predictions"""
        if not self.models:
            # Return rule-based actions if no models
            actions = {}
            if sensor_data["moisture"] < 70:
                actions["water_pump"] = "ON"
            else:
                actions["water_pump"] = "OFF"
                
            if sensor_data["temperature"] < 25:
                actions["heater"] = "ON"
            else:
                actions["heater"] = "OFF"
                
            if sensor_data["ph"] < 6.2:
                actions["ph_corrector"] = "ADD_BASE"
            elif sensor_data["ph"] > 6.8:
                actions["ph_corrector"] = "ADD_ACID"
            else:
                actions["ph_corrector"] = "OK"
                
            return actions
        
        try:
            # Try different action combinations
            best_health = -1
            best_actions = {}
            
            # Simple grid search for optimal actions
            pump_options = ['ON', 'OFF']
            heater_options = ['ON', 'OFF']
            ph_options = ['ADD_BASE', 'ADD_ACID', 'OK']
            
            for pump in pump_options:
                for heater in heater_options:
                    for ph in ph_options:
                        # Modify sensor data based on actions
                        modified_data = sensor_data.copy()
                        
                        if pump == 'ON':
                            modified_data['moisture'] = min(100, modified_data['moisture'] + 10)
                        if heater == 'ON':
                            modified_data['temperature'] = min(40, modified_data['temperature'] + 2)
                        if ph == 'ADD_BASE':
                            modified_data['ph'] = min(8, modified_data['ph'] + 0.3)
                        elif ph == 'ADD_ACID':
                            modified_data['ph'] = max(4, modified_data['ph'] - 0.3)
                        
                        # Predict health with these actions
                        pred = self.predict_plant_health(modified_data, phase, 15)
                        
                        if pred and pred['plant_health'] > best_health:
                            best_health = pred['plant_health']
                            best_actions = {
                                'water_pump': pump,
                                'heater': heater,
                                'ph_corrector': ph
                            }
            
            return best_actions
        except Exception as e:
            print(f"❌ Optimal actions error: {e}")
            return {
                'water_pump': 'ON' if sensor_data['moisture'] < 70 else 'OFF',
                'heater': 'ON' if sensor_data['temperature'] < 25 else 'OFF',
                'ph_corrector': 'ADD_BASE' if sensor_data['ph'] < 6.2 else 'ADD_ACID' if sensor_data['ph'] > 6.8 else 'OK'
            }