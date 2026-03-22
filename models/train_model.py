import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import joblib
import os
import warnings
warnings.filterwarnings('ignore')

class PlantGrowthPredictor:
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.label_encoders = {}
        
    def load_and_prepare_data(self, crop_type="rice"):
        """Load and prepare historical data for training"""
        filepath = f"data/historical/{crop_type}_growth_data.csv"
        df = pd.read_csv(filepath)
        
        # Feature engineering
        df['date'] = pd.to_datetime(df['date'])
        df['day_of_year'] = df['date'].dt.dayofyear
        df['month'] = df['date'].dt.month
        
        # Encode categorical variables
        le_phase = LabelEncoder()
        df['phase_encoded'] = le_phase.fit_transform(df['phase'])
        
        le_pump = LabelEncoder()
        df['pump_encoded'] = le_pump.fit_transform(df['water_pump_status'])
        
        le_heater = LabelEncoder()
        df['heater_encoded'] = le_heater.fit_transform(df['heater_status'])
        
        le_ph = LabelEncoder()
        df['ph_action_encoded'] = le_ph.fit_transform(df['ph_action'])
        
        # Store encoders
        self.label_encoders[crop_type] = {
            'phase': le_phase,
            'pump': le_pump,
            'heater': le_heater,
            'ph_action': le_ph
        }
        
        # Select features for prediction
        features = ['moisture', 'temperature', 'ph', 'day_in_phase', 
                   'phase_encoded', 'pump_encoded', 'heater_encoded', 
                   'ph_action_encoded', 'day_of_year', 'month']
        
        X = df[features]
        
        # Targets
        y_health = df['plant_health']
        y_growth = df['growth_rate']
        y_yield = df['yield_potential']
        
        return X, y_health, y_growth, y_yield
    
    def train_models(self, crop_type="rice"):
        """Train multiple models for different predictions"""
        X, y_health, y_growth, y_yield = self.load_and_prepare_data(crop_type)
        
        # Scale features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        self.scalers[crop_type] = scaler
        
        # Split data
        X_train, X_test, y_health_train, y_health_test = train_test_split(
            X_scaled, y_health, test_size=0.2, random_state=42
        )
        
        # Train models for different predictions
        models = {
            'health': RandomForestRegressor(n_estimators=100, max_depth=15, random_state=42),
            'growth': GradientBoostingRegressor(n_estimators=100, max_depth=8, random_state=42),
            'yield': RandomForestRegressor(n_estimators=150, max_depth=12, random_state=42)
        }
        
        trained_models = {}
        for target_name, model in models.items():
            print(f"\nTraining {target_name} predictor for {crop_type}...")
            
            if target_name == 'health':
                y_train = y_health_train
                y_test = y_health_test
            elif target_name == 'growth':
                y_train = y_growth[X_train.index]
                y_test = y_growth[X_test.index]
            else:  # yield
                y_train = y_yield[X_train.index]
                y_test = y_yield[X_test.index]
            
            # Train model
            model.fit(X_train, y_train)
            
            # Evaluate
            y_pred = model.predict(X_test)
            mse = mean_squared_error(y_test, y_pred)
            r2 = r2_score(y_test, y_pred)
            mae = mean_absolute_error(y_test, y_pred)
            
            print(f"  MSE: {mse:.4f}")
            print(f"  R2 Score: {r2:.4f}")
            print(f"  MAE: {mae:.4f}")
            
            # Cross-validation
            cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='r2')
            print(f"  CV R2 Score: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
            
            trained_models[target_name] = model
        
        self.models[crop_type] = trained_models
        
        # Save models
        os.makedirs("models", exist_ok=True)
        joblib.dump(trained_models, f"models/{crop_type}_models.pkl")
        joblib.dump(scaler, f"models/{crop_type}_scaler.pkl")
        joblib.dump(self.label_encoders[crop_type], f"models/{crop_type}_encoders.pkl")
        
        print(f"\n✅ Models saved for {crop_type}")
        
        return trained_models

# Train models for all crops
if __name__ == "__main__":
    predictor = PlantGrowthPredictor()
    
    for crop in ["rice", "wheat", "corn"]:
        print(f"\n{'='*50}")
        print(f"Training models for {crop.upper()}")
        print('='*50)
        predictor.train_models(crop)