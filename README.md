# OceanEmbed-NIO

**A North Indian Ocean subsurface temperature reconstruction prototype** built around a Streamlit dashboard and a separate FastAPI backend.

The project explores how surface ocean indicators could be used to estimate subsurface temperature profiles and provide context for ocean-science and disaster-management workflows. The longer-term research concept proposes satellite/surface inputs, GLORYS training targets, independent ARGO evaluation, and a physics-aware spatial-temporal model.

> **Current status:** The code in this repository is a demonstrator. Its Random Forest baseline is trained on synthetic relationships, and its validation panel is synthetic. It does not ingest real satellite, GLORYS, or ARGO data and is not an operational ocean or cyclone forecasting system. Do not present the demo metrics as scientific validation.

## Implemented in this prototype

- Streamlit dashboard with manual SST, SSH, chlorophyll-a, salinity, and depth controls.
- FastAPI backend with health, prediction, profile, indicators, and synthetic validation endpoints.
- Request/response validation using Pydantic schemas.
- Reproducible scikit-learn Random Forest baseline trained on generated synthetic samples.
- Plotly temperature-depth visualization.
- Explicit warnings for synthetic outputs, heuristic indicators, and extrapolated profile values.
- Technical documentation, implementation status, and a research development roadmap.

## Technology stack

Python, Streamlit, FastAPI, Pydantic, scikit-learn, NumPy, Pandas, Plotly, and Requests.

## Run locally

Python 3.10 or newer is recommended.

Create and activate a virtual environment:

```bash
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 1. Start the backend

In the project root:

```bash
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```

Backend health: `http://127.0.0.1:8000/health`  
Interactive API docs: `http://127.0.0.1:8000/docs`

### 2. Start the Streamlit frontend

Open a second terminal in the project root, activate the same virtual environment, and run:

```bash
streamlit run app.py
```

Streamlit prints the local dashboard URL, usually `http://localhost:8501`.

If the backend is hosted at another address, set `OCEANEMBED_API_URL` to its base URL. The provided `.env.example` shows the local default.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Backend health and model status |
| POST | `/predict` | Subsurface temperature estimate and demo indicators |
| POST | `/profile` | Temperature-depth profile for selected depths |
| POST | `/indicators` | Indicator values, with unsupported scientific outputs left unavailable |
| POST | `/validate` | Synthetic validation illustration only |

## Project structure

```text
oceanembed-nio/
├── app.py
├── backend/
│   ├── main.py
│   ├── schemas.py
│   └── services/
│       ├── model.py
│       ├── predictor.py
│       ├── indicators.py
│       └── validation.py
├── docs/
│   ├── backend_api_guide.md
│   ├── backend_development_notes.md
│   ├── detailed_project_explanation.md
│   ├── implementation_status_and_roadmap.md
│   └── viva_questions_and_answers.md
├── requirements.txt
└── .env.example
```

## Scientific limitations and next steps

The current prototype does **not** implement real data ingestion, GLORYS/Copernicus preprocessing, ARGO matching, a residual CNN, temporal attention, physics-regularised training, calibrated uncertainty, or a validated 15-depth 3D temperature field. Some displayed indicators are heuristic, and deeper profile values are extrapolated for visualization.

The documented research roadmap is to:

1. Obtain approved GLORYS temperature targets and satellite predictors.
2. Build reproducible NetCDF preprocessing, quality control, and time/grid alignment.
3. Reserve independent ARGO profiles for evaluation.
4. Train and compare a depth-conditioned spatial-temporal model with clearly defined physics-aware losses.
5. Report depth-wise RMSE, bias, correlation, and uncertainty on held-out observations.
6. Derive OHC and thermocline indicators only after defining and validating their methods.

See the `docs/` directory for the detailed explanation, API guide, implementation notes, viva preparation, and development roadmap.

## Project context

Prepared for Smart India Hackathon 2026 problem statement **SIH26066**. The project concept is research-oriented; the code here demonstrates the current software prototype rather than the full proposed system.

## License

No open-source license is currently specified. All rights remain with the respective project contributors unless a license is added.
