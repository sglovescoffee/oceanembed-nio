# Backend Development Notes

## Current model contract

The baseline consumes five scalar features:
1. SST (°C)
2. SSH anomaly (m)
3. Chlorophyll-a
4. SSS (PSU)
5. Target depth (m)

It returns a single estimated temperature plus a tree-spread diagnostic. The model was trained on synthetic formula-generated data. Tree spread is not a calibrated confidence interval.

## Replacing the baseline

A future research model should expose a stable service function accepting harmonized tensors and returning:
- temperature at the SIH standard depth levels,
- a depth-wise uncertainty estimate,
- optional quality masks.

Keep API schemas stable where possible, then replace the implementation behind `predictor.py`.

## Scientific safeguards

- Do not call synthetic metrics ARGO validation.
- Do not call the heuristic risk score a cyclone probability.
- OHC requires a vertical temperature profile and reference temperature, plus appropriate physical constants and integration bounds.
- Thermocline depth requires a vertical profile and a documented gradient/criterion.
- Confidence must be calibrated against held-out observations, not equated to random-forest tree spread.
- Independent ARGO profiles must not leak into training or model selection.
