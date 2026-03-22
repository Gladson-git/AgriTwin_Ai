from enum import Enum
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

class GrowthPhase(Enum):
    GERMINATION = "germination"
    SEEDLING = "seedling"
    VEGETATIVE = "vegetative"
    REPRODUCTIVE = "reproductive"
    MATURATION = "maturation"
    HARVEST = "harvest"

class PlantGrowthSimulator:
    def __init__(self, crop_type="rice"):
        self.crop_type = crop_type
        self.set_crop_parameters()
        
    def set_crop_parameters(self):
        """Set crop-specific growth parameters"""
        if self.crop_type == "rice":
            self.phases = {
                GrowthPhase.GERMINATION: {"duration": 7, "ideal_moisture": 85, "ideal_temp": 30, "ideal_ph": 6.5},
                GrowthPhase.SEEDLING: {"duration": 14, "ideal_moisture": 80, "ideal_temp": 28, "ideal_ph": 6.5},
                GrowthPhase.VEGETATIVE: {"duration": 30, "ideal_moisture": 75, "ideal_temp": 28, "ideal_ph": 6.3},
                GrowthPhase.REPRODUCTIVE: {"duration": 25, "ideal_moisture": 70, "ideal_temp": 27, "ideal_ph": 6.2},
                GrowthPhase.MATURATION: {"duration": 15, "ideal_moisture": 65, "ideal_temp": 26, "ideal_ph": 6.0},
                GrowthPhase.HARVEST: {"duration": 5, "ideal_moisture": 60, "ideal_temp": 25, "ideal_ph": 6.0}
            }
        elif self.crop_type == "wheat":
            self.phases = {
                GrowthPhase.GERMINATION: {"duration": 10, "ideal_moisture": 75, "ideal_temp": 22, "ideal_ph": 6.5},
                GrowthPhase.SEEDLING: {"duration": 20, "ideal_moisture": 70, "ideal_temp": 20, "ideal_ph": 6.5},
                GrowthPhase.VEGETATIVE: {"duration": 35, "ideal_moisture": 65, "ideal_temp": 18, "ideal_ph": 6.3},
                GrowthPhase.REPRODUCTIVE: {"duration": 30, "ideal_moisture": 60, "ideal_temp": 20, "ideal_ph": 6.2},
                GrowthPhase.MATURATION: {"duration": 20, "ideal_moisture": 55, "ideal_temp": 22, "ideal_ph": 6.0},
                GrowthPhase.HARVEST: {"duration": 5, "ideal_moisture": 50, "ideal_temp": 23, "ideal_ph": 6.0}
            }