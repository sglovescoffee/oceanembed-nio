import numpy as np
from backend.schemas import PredictionRequest, ProfileRequest
from backend.services.model import predict_temperature

WARNING = (
    "DEMO ONLY: trained on synthetic relationships. Not a validated ocean forecast "
    "or an operational cyclone warning."
)

def clamp(value, low=0.0, high=100.0):
    return float(np.clip(value, low, high))

def risk_label(score):
    if score < 25: return "Low"
    if score < 50: return "Moderate"
    if score < 75: return "High"
    return "Critical"

def predict_ocean(req: PredictionRequest):
    temp, uncertainty = predict_temperature(req.sst, req.ssh, req.chl, req.sss, req.depth)
    anomaly = req.sst - 27.5
    cyclone = clamp(
        25 + 17 * max(0, req.sst - 28)
        + 30 * max(0, req.ssh) + 7 * max(0, 34 - req.sss)
    )
    mhw = clamp(50 + 30 * anomaly)
    ecosystem = clamp(
        20 + 22 * abs(anomaly) + 10 * abs(req.sss - 34)
        + 8 * max(0, req.chl - 0.8)
    )
    return {
        "predicted_temperature_c": round(temp, 3),
        "sst_anomaly_c": round(anomaly, 3),
        "cyclone_ocean_risk": round(cyclone, 2),
        "cyclone_risk_label": risk_label(cyclone),
        "marine_heatwave_index": round(mhw, 2),
        "marine_heatwave_signal": bool(anomaly >= 1.0),
        "ecosystem_risk": round(ecosystem, 2),
        "ecosystem_risk_label": risk_label(ecosystem),
        "model_type": "Synthetic-data RandomForest baseline",
        "model_tree_spread_c": round(uncertainty, 3),
        "warning": WARNING,
    }

def predict_profile(req: ProfileRequest):
    allowed = {0, 50, 100, 150, 200, 300, 500, 750, 1000}
    depths = req.depths
    if not depths or any(d not in allowed for d in depths):
        return {"error": f"Choose depths from {sorted(allowed)}"}
    values = []
    for d in depths:
        if d == 0:
            temp = req.sst
            spread = 0.0
        elif d in [50, 100, 150, 200]:
            temp, spread = predict_temperature(req.sst, req.ssh, req.chl, req.sss, d)
        else:
            anchor, spread = predict_temperature(req.sst, req.ssh, req.chl, req.sss, 200)
            # Extrapolation for visualization only; not a trained prediction.
            temp = anchor - (d - 200) * 0.012
        values.append({"depth_m": d, "temperature_c": round(float(temp), 3),
                       "tree_spread_c": round(float(spread), 3),
                       "is_extrapolated": d > 200})
    return {"profile": values, "warning": WARNING}
