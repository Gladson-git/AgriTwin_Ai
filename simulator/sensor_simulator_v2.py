"""
Smart Sensor Simulator for Plant Growth
"""
import sys
import os
import random
import numpy as np
from datetime import datetime
import json
from pathlib import Path

# Add project root to path
ROOT_DIR = Path(__file__).parent.parent
sys.path.append(str(ROOT_DIR))

class SmartSensorSimulator:
    def __init__(self, crop_type="rice", use_ml=True):
        self.crop_type = crop_type
        self.use_ml = use_ml
        self.load_crop_profile()
        self.growth_phase = "vegetative"
        self.day = 1
        self.hour = 0
        self.trend = {'moisture': 0, 'temperature': 0, 'ph': 0}
        self.weather_pattern = self.generate_weather_pattern()
        
    def load_crop_profile(self):
        """Load crop profile"""
        try:
            profile_path = Path(__file__).parent.parent / "config" / "crop_profiles" / f"{self.crop_type}.json"
            with open(profile_path) as f:
                self.profile = json.load(f)
        except Exception as e:
            print(f"⚠️ Using default profile in simulator: {e}")
            self.profile = {
                "crop": self.crop_type.capitalize(),
                "ideal_moisture": 70,
                "ideal_temperature": 25,
                "ideal_ph": 6.5
            }
    
    def generate_weather_pattern(self):
        """Generate a weather pattern for simulation"""
        return {
            'rain_chance': random.uniform(0.1, 0.4),
            'heat_wave_days': random.randint(0, 5),
            'cold_snap_days': random.randint(0, 5)
        }
    
    def read_sensors(self):
        """Read sensors with realistic patterns"""
        # Update time
        self.hour = (self.hour + 1) % 24
        if self.hour == 0:
            self.day += 1
            self.update_growth_phase()
        
        # Get phase-specific ideal values
        phase_data = self.profile.get('phases', {}).get(self.growth_phase, {})
        base_moisture = phase_data.get('ideal_moisture', self.profile.get('ideal_moisture', 70))
        base_temp = phase_data.get('ideal_temp', self.profile.get('ideal_temperature', 25))
        base_ph = phase_data.get('ideal_ph', self.profile.get('ideal_ph', 6.5))
        
        # Update trends
        self.update_trends()
        
        # Add diurnal cycle for temperature
        if 6 <= self.hour <= 18:  # Day time
            temp_variation = 3 * np.sin(np.pi * (self.hour - 6) / 12)
        else:  # Night time
            if self.hour < 6:
                temp_variation = -2 * (6 - self.hour) / 6
            else:
                temp_variation = -2 * (self.hour - 18) / 6
        
        # Add weather effects
        weather_effect = 0
        if random.random() < self.weather_pattern['rain_chance']:
            weather_effect = random.uniform(5, 15)  # Rain increases moisture
            temp_variation -= random.uniform(1, 3)  # Rain cools temperature
        
        # Calculate final values
        moisture = base_moisture + self.trend['moisture'] + weather_effect + random.gauss(0, 3)
        temperature = base_temp + temp_variation + self.trend['temperature'] + random.gauss(0, 1)
        ph = base_ph + self.trend['ph'] + random.gauss(0, 0.1)
        
        # Ensure values are within realistic ranges
        moisture = max(20, min(100, moisture))
        temperature = max(10, min(45, temperature))
        ph = max(4.5, min(8.5, ph))
        
        # Determine growth phase based on day
        self.update_growth_phase_by_day()
        
        return {
            "moisture": round(moisture, 1),
            "temperature": round(temperature, 1),
            "ph": round(ph, 2),
            "growth_phase": self.growth_phase,
            "day": self.day,
            "hour": self.hour,
            "timestamp": datetime.now().isoformat()
        }
    
    def update_trends(self):
        """Update daily trends"""
        # Random walk for trends
        self.trend['moisture'] += random.gauss(0, 0.3)
        self.trend['temperature'] += random.gauss(0, 0.2)
        self.trend['ph'] += random.gauss(0, 0.02)
        
        # Mean-revert trends
        for key in self.trend:
            self.trend[key] *= 0.98
    
    def update_growth_phase(self):
        """Update growth phase based on day"""
        if 'phases' in self.profile:
            phases = list(self.profile['phases'].keys())
            days_accumulated = 0
            for phase in phases:
                duration = self.profile['phases'][phase].get('duration', 30)
                if self.day < days_accumulated + duration:
                    self.growth_phase = phase
                    break
                days_accumulated += duration
        else:
            # Simple phase progression if no phases defined
            if self.day < 20:
                self.growth_phase = "germination"
            elif self.day < 40:
                self.growth_phase = "seedling"
            elif self.day < 70:
                self.growth_phase = "vegetative"
            elif self.day < 100:
                self.growth_phase = "reproductive"
            elif self.day < 120:
                self.growth_phase = "maturation"
            else:
                self.growth_phase = "harvest"
    
    def update_growth_phase_by_day(self):
        """Update growth phase based on day (simplified)"""
        if self.growth_phase == "germination" and self.day > 10:
            self.growth_phase = "seedling"
        elif self.growth_phase == "seedling" and self.day > 25:
            self.growth_phase = "vegetative"
        elif self.growth_phase == "vegetative" and self.day > 55:
            self.growth_phase = "reproductive"
        elif self.growth_phase == "reproductive" and self.day > 85:
            self.growth_phase = "maturation"
        elif self.growth_phase == "maturation" and self.day > 110:
            self.growth_phase = "harvest"