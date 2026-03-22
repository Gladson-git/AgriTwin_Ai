import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from growth_phases import PlantGrowthSimulator, GrowthPhase
import os

class HistoricalDataGenerator:
    def __init__(self, crop_type="rice", num_cycles=10):
        self.simulator = PlantGrowthSimulator(crop_type)
        self.crop_type = crop_type
        self.num_cycles = num_cycles
        
    def generate_growth_cycle(self, cycle_id, start_date):
        """Generate one complete growth cycle with realistic variations"""
        data = []
        current_date = start_date
        
        for phase, params in self.simulator.phases.items():
            for day in range(params["duration"]):
                # Add realistic variations
                moisture = params["ideal_moisture"] + np.random.normal(0, 5)
                temperature = params["ideal_temp"] + np.random.normal(0, 2)
                ph = params["ideal_ph"] + np.random.normal(0, 0.3)
                
                # Add trend within phase
                progress = day / params["duration"]
                moisture += progress * np.random.uniform(-3, 3)
                
                # Simulate environmental effects
                if random.random() > 0.7:  # Random rain event
                    moisture += 10
                
                # Calculate plant health based on parameters
                health = self.calculate_health(
                    moisture, temperature, ph, 
                    params["ideal_moisture"], 
                    params["ideal_temp"], 
                    params["ideal_ph"]
                )
                
                # Simulate growth and yield impact
                growth_rate = self.calculate_growth_rate(health)
                yield_potential = self.calculate_yield_potential(health, progress)
                
                data.append({
                    'cycle_id': cycle_id,
                    'date': current_date,
                    'phase': phase.value,
                    'day_in_phase': day,
                    'moisture': round(moisture, 2),
                    'temperature': round(temperature, 2),
                    'ph': round(ph, 2),
                    'plant_health': round(health, 2),
                    'growth_rate': round(growth_rate, 3),
                    'yield_potential': round(yield_potential, 2),
                    'cumulative_yield': 0,  # Will calculate later
                    'water_pump_status': 'ON' if moisture < params["ideal_moisture"] - 5 else 'OFF',
                    'heater_status': 'ON' if temperature < params["ideal_temp"] - 2 else 'OFF',
                    'ph_action': self.determine_ph_action(ph, params["ideal_ph"])
                })
                
                current_date += timedelta(days=1)
        
        # Calculate cumulative yield
        df = pd.DataFrame(data)
        df['cumulative_yield'] = df['yield_potential'].cumsum()
        
        return df
    
    def calculate_health(self, moisture, temp, ph, ideal_m, ideal_t, ideal_ph):
        """Calculate plant health based on parameter deviations"""
        m_score = max(0, 100 - abs(moisture - ideal_m) * 2)
        t_score = max(0, 100 - abs(temp - ideal_t) * 3)
        ph_score = max(0, 100 - abs(ph - ideal_ph) * 20)
        
        return (m_score + t_score + ph_score) / 3
    
    def calculate_growth_rate(self, health):
        """Calculate growth rate based on health"""
        return health / 100 * np.random.uniform(0.8, 1.2)
    
    def calculate_yield_potential(self, health, progress):
        """Calculate yield potential based on health and growth stage"""
        base_yield = health / 100 * np.random.uniform(0.5, 1.5)
        stage_multiplier = 0.5 + progress  # Increases through growth stage
        return base_yield * stage_multiplier
    
    def determine_ph_action(self, current_ph, ideal_ph):
        """Determine pH correction action"""
        if current_ph < ideal_ph - 0.3:
            return "ADD_BASE"
        elif current_ph > ideal_ph + 0.3:
            return "ADD_ACID"
        else:
            return "OK"
    
    def generate_dataset(self):
        """Generate complete historical dataset"""
        all_data = []
        start_date = datetime(2020, 1, 1)
        
        for cycle in range(self.num_cycles):
            cycle_data = self.generate_growth_cycle(cycle, start_date)
            all_data.append(cycle_data)
            start_date += timedelta(days=120)  # Gap between cycles
        
        final_df = pd.concat(all_data, ignore_index=True)
        
        # Save to CSV
        os.makedirs("data/historical", exist_ok=True)
        filename = f"data/historical/{self.crop_type}_growth_data.csv"
        final_df.to_csv(filename, index=False)
        print(f"Generated {len(final_df)} records for {self.crop_type}")
        
        return final_df

# Generate data for different crops
if __name__ == "__main__":
    for crop in ["rice", "wheat", "corn"]:
        generator = HistoricalDataGenerator(crop_type=crop, num_cycles=5)
        generator.generate_dataset()