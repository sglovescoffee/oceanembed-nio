from pydantic import BaseModel, Field
from typing import List

class PredictionRequest(BaseModel):
    sst: float = Field(29.0, ge=20, le=35, description="Sea surface temperature in °C")
    ssh: float = Field(0.15, ge=-0.5, le=0.6, description="Sea surface height anomaly in m")
    chl: float = Field(0.45, ge=0.01, le=2.0, description="Chlorophyll-a concentration")
    sss: float = Field(34.2, ge=30, le=38, description="Sea surface salinity in PSU")
    depth: int = Field(100, description="Target depth in metres")

    @classmethod
    def validate_depth(cls, value):
        if value not in [50, 100, 150, 200]:
            raise ValueError("Depth must be one of 50, 100, 150, 200 m")
        return value

class PredictionResponse(BaseModel):
    predicted_temperature_c: float
    sst_anomaly_c: float
    cyclone_ocean_risk: float
    cyclone_risk_label: str
    marine_heatwave_index: float
    marine_heatwave_signal: bool
    ecosystem_risk: float
    ecosystem_risk_label: str
    model_type: str
    model_tree_spread_c: float
    warning: str

class ProfileRequest(PredictionRequest):
    depths: List[int] = Field(default_factory=lambda: [0, 50, 100, 150, 200, 300, 500])

class ValidationRequest(BaseModel):
    n_samples: int = Field(40, ge=10, le=500)
    noise_std: float = Field(0.35, ge=0.01, le=2.0)
