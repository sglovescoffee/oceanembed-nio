from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.schemas import PredictionRequest, PredictionResponse, ProfileRequest, ValidationRequest
from backend.services.predictor import predict_ocean, predict_profile
from backend.services.validation import run_demo_validation
from backend.services.indicators import calculate_indicators

app = FastAPI(
    title="OceanEmbed-NIO API",
    description="Backend API for the OceanEmbed-NIO subsurface ocean temperature reconstruction prototype.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict this to the frontend origin when deploying publicly.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"project": "OceanEmbed-NIO", "status": "running", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "ok", "model": "synthetic-data RandomForest baseline", "production_ready": False}

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    return predict_ocean(request)

@app.post("/profile")
def profile(request: ProfileRequest):
    return predict_profile(request)

@app.post("/indicators")
def indicators(request: PredictionRequest):
    result = predict_ocean(request)
    return calculate_indicators(result)

@app.post("/validate")
def validate(request: ValidationRequest):
    return run_demo_validation(request.n_samples, request.noise_std)
