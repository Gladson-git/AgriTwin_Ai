"""
Minimal API that definitely works
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random
from datetime import datetime
import uvicorn

app = FastAPI()

# Allow all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "Minimal API Working!",
        "status": "active",
        "time": str(datetime.now())
    }

@app.get("/latest")
async def get_latest():
    # Simulate sensor data
    sensor = {
        "moisture": random.randint(40, 90),
        "temperature": random.randint(20, 35),
        "ph": round(random.uniform(5.5, 7.5), 2)
    }
    
    # Simple rules
    actions = {
        "water_pump": "ON" if sensor["moisture"] < 70 else "OFF",
        "heater": "ON" if sensor["temperature"] < 25 else "OFF",
        "ph_corrector": "ADD_BASE" if sensor["ph"] < 6.2 else "ADD_ACID" if sensor["ph"] > 6.8 else "OK"
    }
    
    return {
        "sensor": sensor,
        "actions": actions,
        "predictions": {
            "plant_health": random.uniform(70, 95),
            "growth_rate": random.uniform(0.5, 1.5),
            "yield_potential": random.uniform(50, 100),
            "confidence": random.uniform(70, 95)
        },
        "growth_phase": random.choice(["germination", "seedling", "vegetative", "reproductive"]),
        "day_in_phase": random.randint(1, 30)
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)