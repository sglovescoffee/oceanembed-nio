# OceanEmbed-NIO: Detailed Project Explanation

## 1. Project identity

- **Project:** OceanEmbed-NIO
- **Hackathon:** Smart India Hackathon 2026
- **Problem statement:** SIH26066
- **Theme/category in the pitch deck:** Disaster Management / Software
- **Geographic scope:** North Indian Ocean, 5°N–30°N and 45°E–105°E
- **Core goal:** Reconstruct the three-dimensional subsurface ocean-temperature field from surface observations and convert the reconstructed field into useful ocean-state indicators for disaster-management and ocean-science workflows.

The central problem is that satellites observe many ocean-surface properties, while subsurface temperature observations from profiling floats are spatially and temporally sparse. The proposed system learns relationships between surface conditions and the vertical ocean-temperature structure, producing an estimate at multiple depths.

## 2. Problem being addressed

Sea-surface temperature alone does not describe the full thermal state of the upper ocean. Temperature below the surface, the depth of the thermocline, and the amount of heat stored in the upper ocean can all matter when assessing the ocean environment associated with severe weather and longer-term marine conditions.

ARGO profiling floats provide in-situ vertical observations, but they are not a continuous measurement at every point and every time. The project therefore proposes using broad-coverage surface observations together with learned relationships to estimate a spatially continuous, depth-resolved temperature field.

**Plain-language explanation:** satellites provide clues about the surface; ARGO provides direct but scattered underwater profiles; the model learns how these clues relate and estimates the underwater temperature between observed profiles.

## 3. Proposed solution

The pitch deck proposes a pipeline with six stages:

1. **Surface data collection** — gather sea-surface temperature (SST), sea-surface salinity (SSS), sea-level anomaly/height (SLA/SSH), surface current components (U/V), and wind components (U/V).
2. **Harmonization** — perform quality control, align time, regrid data to daily 0.25° grids, normalize variables, and retain masks for missing or invalid observations.
3. **Ocean embedding** — use a residual CNN and temporal attention to learn spatial and temporal patterns in the surface variables. The learned latent representation is intended to capture signals associated with thermocline displacement, eddies, and mixing.
4. **Depth-wise decoding** — condition the decoder on depth and predict temperature at the 15 SIH standard depth levels between the surface and 1000 m.
5. **Independent validation** — train against GLORYS temperature targets and evaluate against independent ARGO profiles. Report depth-wise RMSE, bias, and correlation.
6. **Delivery** — present maps and 3D temperature fields, together with upper-ocean heat content (OHC), thermocline information, thermal anomalies, and confidence/uncertainty.

The pitch deck identifies a proof-of-concept focus over the Bay of Bengal and Arabian Sea before scaling across the North Indian Ocean.

## 4. Proposed architecture

```text
Satellite / surface products
(SST, SSS, SLA/SSH, U/V currents, U/V winds)
                  |
                  v
       Quality control and harmonization
       daily time alignment, 0.25° grid,
          normalization, missing masks
                  |
                  v
       Spatial-temporal ocean encoder
       residual CNN + temporal attention
                  |
                  v
       Depth-conditioned decoder
       temperature at 15 standard levels
                  |
                  v
      Reconstructed 3D temperature field
                  |
          +-------+---------+
          |                 |
          v                 v
  Independent ARGO      Derived indicators
  validation            OHC, thermocline,
  RMSE / bias / R       thermal anomaly,
                        confidence by depth
          |                 |
          +-------+---------+
                  v
       Interactive decision-support UI
```

### Why each component is present

- **Residual CNN:** extracts local spatial patterns from gridded ocean variables. Residual connections are proposed to help train a deeper convolutional network.
- **Temporal attention:** allows the model to weight information from different time steps rather than treating every time step as equally informative.
- **Depth-conditioned decoder:** uses a requested depth or depth-level representation to produce a vertical temperature profile rather than one surface-only output.
- **Physics-aware objective:** encourages physically coherent vertical structure in addition to matching training temperatures.
- **Confidence-aware output:** communicates that estimates have different uncertainty at different depths; deep-ocean estimates should not be presented with unjustified certainty.

These are the proposed model choices from the pitch deck. The current application does not yet implement this CNN/attention architecture.

## 5. Data sources and their roles

| Source / variable | Role in proposed system |
|---|---|
| Satellite SST | Surface thermal input |
| Satellite SSS | Surface salinity input |
| SSH/SLA | Sea-level/dynamic surface signal |
| U/V surface currents | Surface circulation input |
| U/V winds | Atmospheric forcing/context input |
| GLORYS12V1 / Copernicus Marine | Temperature training target/reference field |
| ARGO profiles | Independent in-situ evaluation |

The deck lists GLORYS12V1 as the training target and ARGO as the independent test source. This separation is important: evaluation should use ARGO observations that were not used to fit the model, otherwise reported accuracy can be overly optimistic.

The pitch deck mentions daily 0.25° grids and 15 standard depth levels from 0 to 1000 m. The exact depth list and variable-specific product details should be taken from the official SIH problem statement and dataset metadata when implementing ingestion; they are not encoded in the current prototype.

## 6. Physics-aware learning

The proposed loss in the pitch deck is:

\[
L = \lambda_1 L_{temp} + \lambda_2 L_{smooth} + \lambda_3 L_{gradient}
\]

- **Temperature loss (\(L_{temp}\))**: penalizes differences between predicted and target temperatures.
- **Vertical smoothness loss (\(L_{smooth}\))**: discourages implausible abrupt changes between adjacent depth levels, while care is needed not to erase real sharp thermoclines.
- **Thermal-gradient loss (\(L_{gradient}\))**: encourages the predicted vertical temperature gradient to represent the target gradient and thermocline structure.
- **Weights (\(\lambda_1,\lambda_2,\lambda_3\))**: control the relative contribution of each objective and must be tuned using validation data.

The pitch deck does not specify the exact mathematical definitions, masking strategy, or values of the three weights. Those are implementation decisions still to be made.

## 7. Intended outputs and their meaning

### 7.1 Three-dimensional temperature field
A temperature estimate for each grid cell, date, and selected depth. The pitch deck specifies 15 depth levels between 0 and 1000 m.

### 7.2 Upper-ocean heat content (OHC)
A derived measure of heat stored in a specified upper-ocean layer. Its implementation requires a defined reference temperature, integration depth, seawater density/heat-capacity assumptions, and correct depth-layer integration. The pitch deck names OHC as an output but does not define its exact formula or integration convention.

### 7.3 Thermocline depth
An estimate of the depth range where temperature decreases most rapidly with depth, subject to a clearly defined detection method. The deck identifies thermocline information as an indicator but does not specify the algorithm.

### 7.4 Thermal anomaly
Difference between a temperature estimate and an appropriate climatological or baseline temperature for the same location, depth, and time of year. A scientifically meaningful anomaly requires a documented baseline period and method.

### 7.5 Confidence / uncertainty
An estimate of model uncertainty, preferably reported by depth and location. The deck calls for depth-dependent confidence but does not specify a statistical method. It should be calibrated against held-out observations rather than invented from a visual score.

### 7.6 Validation metrics
- **RMSE:** square root of mean squared prediction error; penalizes larger errors more strongly.
- **Bias:** mean(predicted − observed); indicates systematic warm or cold bias.
- **Correlation (R):** measures co-variation between predicted and observed values, but does not by itself prove small errors or unbiased predictions.

Metrics should be computed on matched prediction/observation pairs, with clear handling of space, time, depth, and missing data. Report them separately by depth and region.

## 8. Current interactive prototype: what the code actually does

The supplied `app.py` is a Streamlit dashboard. It uses NumPy, Pandas, Plotly, and scikit-learn.

### 8.1 Demo model training

`train_demo_model()` creates 6,000 synthetic samples using a fixed random seed. Five inputs are generated:
- SST between 24 and 32
- SSH between -0.5 and 0.6
- Chlorophyll-a between 0.05 and 1.5
- SSS between 31 and 37
- Depth selected from 50, 100, 150, and 200 m

It creates a synthetic target using a hand-written equation:

\[
T_{target}=SST-0.025(depth)-1.1(CHL)+1.5(SSH)-0.28(SSS-34)+\epsilon
\]

where \(\epsilon\) is random noise. A `RandomForestRegressor` with 120 trees and maximum depth 14 is fitted to these generated examples. The model is cached with Streamlit's `st.cache_resource`.

This is a demonstration relationship, not a model trained on satellite, GLORYS, or ARGO observations.

### 8.2 Prediction function

`predict_all(sst, ssh, chl, sss, depth)`:
1. Builds one feature row and predicts subsurface temperature with the Random Forest.
2. Calculates a heuristic cyclone/ocean score from SST excess, positive SSH, and low salinity.
3. Calculates SST anomaly against a fixed 27.5 °C baseline.
4. Converts the anomaly to a demonstration marine-heatwave index and flags a signal at an anomaly of at least 1 °C.
5. Calculates a heuristic ecosystem score from anomaly magnitude, salinity departure, and chlorophyll above a threshold.

The risk scores are manually designed formulas, not calibrated probabilities and not official warning levels.

### 8.3 Dashboard controls and displays

The sidebar allows the user to change SST, SSH, CHL, SSS, and prediction depth, then click **Run OceanEmbed Prediction**.

The page displays:
- current input values;
- predicted temperature at the selected depth;
- cyclone/ocean risk score and a Low/Moderate/High/Critical label;
- SST anomaly and marine-heatwave signal;
- ecosystem-risk score;
- a temperature-depth profile;
- a table explaining the input variables;
- a pipeline diagram;
- an ARGO-style validation scatter plot and RMSE/MAE;
- decision-support summary messages.

### 8.4 Important limitations inside the current dashboard

- The model training data are synthetic.
- The 27.5 °C anomaly baseline is fixed and is not a location-/season-specific climatology.
- The risk formulas are heuristic indicators.
- The validation panel creates synthetic values with random noise; its RMSE and MAE are not real validation results.
- The displayed profile includes simple extrapolated values at 300 m and 500 m rather than model predictions at those depths.
- The application has no data ingestion pipeline, geographic map, FastAPI service, real-time satellite feed, real GLORYS loader, ARGO matching workflow, or trained PyTorch model.
- The current app predicts one selected depth from five manually entered values; it does not reconstruct a daily 0.25° regional 3D field at 15 depths.

## 9. Technologies

### Present in the runnable prototype
- Python
- Streamlit — web dashboard and controls
- NumPy — numerical arrays and synthetic data generation
- Pandas — input summary table
- Plotly — temperature profile and validation scatter plot
- scikit-learn — Random Forest regression

### Proposed in the pitch deck for the full system
- NetCDF and xarray — scientific gridded data handling
- xESMF / CDO — regridding and grid harmonization
- PyTorch — CNN and temporal-attention model
- FastAPI — local-first inference API
- Streamlit — user interface
- Plotly / PyDeck — plots and geospatial visualization

Do not list proposed libraries as implemented dependencies until the corresponding code exists.

## 10. End-user workflow envisioned

1. Select a date and geographic point/region on the North Indian Ocean map.
2. Load or select the available surface observation fields.
3. Run the reconstruction model.
4. View the temperature profile and horizontal/depth slices.
5. Inspect confidence or uncertainty at each depth.
6. Review thermocline and OHC-derived context.
7. Compare predictions with independent ARGO observations and depth-wise validation metrics.
8. Use the output as decision-support context alongside official meteorological and oceanographic advisories.

The current app only supports manual numerical input and dashboard output; the map and data-selection workflow is a future implementation target.

## 11. Expected users and impact

As framed in the pitch deck, the intended users and beneficiaries include disaster-management stakeholders, ocean researchers, operational analysts, and marine/climate monitoring workflows.

Potential value:
- provide a more continuous view of subsurface thermal structure between sparse profiles;
- support analysis of upper-ocean heat storage and thermocline conditions relevant to cyclone-environment assessment;
- enable rapid regional exploration after model inference;
- support marine heatwave, fisheries, and climate-monitoring research.

The tool should be described as decision support, not as a replacement for official cyclone forecasts or numerical ocean models.

## 12. Summary

OceanEmbed-NIO aims to infer the hidden three-dimensional subsurface thermal state of the North Indian Ocean by combining surface observations with a physics-aware deep-learning model. GLORYS is proposed as the training target and ARGO as independent validation. The intended product is a daily, depth-resolved temperature field with uncertainty and derived ocean indicators. The supplied code is an interactive synthetic-data prototype that demonstrates the user interface and concept, not the final scientific system.
