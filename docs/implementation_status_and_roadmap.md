# Implementation Status and Development Roadmap

## A. What is present in the supplied package

| Capability | Status | Evidence |
|---|---|---|
| Streamlit interactive dashboard | Implemented | `app.py` |
| Manual SST/SSH/CHL/SSS/depth controls | Implemented | Sidebar sliders/selectbox |
| Random Forest demo temperature prediction | Implemented on synthetic data | `train_demo_model()` |
| Heuristic cyclone/ocean score | Demo only | `predict_all()` |
| SST anomaly / MHW signal | Demo only; fixed baseline | `predict_all()` |
| Heuristic ecosystem score | Demo only | `predict_all()` |
| Temperature-depth plot | Implemented with model values at 50–200 m and simple deeper extrapolation | Profile section |
| ARGO comparison panel | Synthetic demonstration only | Random synthetic observed/predicted arrays |
| Real satellite data ingestion | Not implemented in supplied code | No loader or external data connection |
| GLORYS training workflow | Not implemented | No GLORYS ingestion/training |
| ARGO independent validation | Not implemented | No ARGO file loading/matching |
| PyTorch residual CNN + temporal attention | Not implemented | No PyTorch model |
| Physics regularization | Not implemented | No physics loss |
| 15-level 0–1000 m reconstruction | Not implemented | App accepts 50/100/150/200 m |
| Confidence/uncertainty estimation | Not implemented | No uncertainty model |
| FastAPI service | Not implemented | No API module |
| Geographic map / 3D regional field | Not implemented | No map layer or gridded output |

## B. Recommended implementation sequence

### Phase 1 — Data foundation
1. Obtain the exact SIH26066 data-variable and depth specifications.
2. Download a small, manageable North Indian Ocean subset of GLORYS temperature and required surface variables.
3. Obtain matching satellite products for SST, SSS, SLA/SSH, U/V currents, and U/V winds.
4. Obtain ARGO profiles for independent evaluation.
5. Create reproducible scripts to inspect NetCDF metadata, quality-control variables, harmonize timestamps, regrid to the target 0.25° grid, normalize variables, and preserve missing-data masks.
6. Split by time and/or float/location to prevent leakage between training and evaluation.

### Phase 2 — Scientific baseline
1. Build a simple baseline model before a large deep-learning model.
2. Train against GLORYS temperature targets at the required depth levels.
3. Evaluate on held-out GLORYS samples for development, then perform independent ARGO evaluation.
4. Report RMSE, bias, and correlation by depth, region, and time period.
5. Compare the model against simple baselines (for example, climatology or persistence where appropriate).

### Phase 3 — OceanEmbed model
1. Implement the residual CNN spatial encoder.
2. Add temporal input windows and temporal attention.
3. Implement a depth-conditioned decoder for the 15 target levels.
4. Add temperature, vertical smoothness, and thermal-gradient loss terms.
5. Tune loss weights on a validation split.
6. Add a defensible uncertainty method and evaluate calibration by depth.

### Phase 4 — Derived indicators
1. Define and document OHC integration depth, reference temperature, and physical constants.
2. Define a reproducible thermocline-depth detection method.
3. Define anomaly climatology period and seasonal baseline.
4. Test each derived product against appropriate reference data and domain expertise.
5. Keep cyclone-related outputs as environmental context unless separately validated for forecasting skill.

### Phase 5 — Product interface
1. Add a map for date and location/region selection.
2. Show horizontal slices and vertical profiles from the 3D field.
3. Show uncertainty and data-availability masks.
4. Display ARGO matchups and validation metrics.
5. Add FastAPI only if separating inference from the Streamlit UI is useful.
6. Package cached demo cases for offline presentation.

## C. Scientific and engineering safeguards

- Never call synthetic demo scores measured model accuracy.
- Never call a heuristic risk score a probability.
- Keep independent ARGO data out of training and hyperparameter tuning.
- Report performance by depth; deep-ocean skill may be weaker.
- Preserve missing-data masks and document regridding choices.
- Validate temporal and spatial alignment before calculating metrics.
- Show uncertainty rather than implying equal reliability at all depths.
- Present the tool as complementary decision support, not an official warning service.
