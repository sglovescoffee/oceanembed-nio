# Backend and API Guide

## Why a backend?

The Streamlit interface is now a client. It sends JSON requests to FastAPI, which validates inputs, invokes the model/service layer, and returns JSON results. This separates presentation from inference and makes it easier to replace the demo estimator with a trained research model later.

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Backend status |
| POST | `/predict` | Predict target-depth temperature and demo indicators |
| POST | `/profile` | Return a requested depth profile |
| POST | `/indicators` | Return available indicators and explicit unavailable values |
| POST | `/validate` | Generate synthetic validation illustration |

## Example request

```json
{
  "sst": 29.0,
  "ssh": 0.15,
  "chl": 0.45,
  "sss": 34.2,
  "depth": 100
}
```

## Design notes

- `backend/main.py`: API routes and application setup.
- `backend/schemas.py`: request/response validation.
- `backend/services/model.py`: deterministic model construction and inference.
- `backend/services/predictor.py`: prediction and profile assembly.
- `backend/services/indicators.py`: indicator response, with unsupported scientific values left null.
- `backend/services/validation.py`: synthetic metric illustration only.

The profile extrapolates beyond 200 m for a visual demonstration. Those values are flagged `is_extrapolated=true` and are not model predictions.
