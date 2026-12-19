import numpy as np

def run_demo_validation(n_samples=40, noise_std=0.35):
    """
    Synthetic self-consistency illustration only. This is NOT ARGO validation.
    """
    rng = np.random.default_rng(10)
    observed = np.linspace(20, 30, n_samples)
    predicted = observed + rng.normal(0, noise_std, n_samples)
    error = predicted - observed
    rmse = float(np.sqrt(np.mean(error ** 2)))
    mae = float(np.mean(np.abs(error)))
    bias = float(np.mean(error))
    corr = float(np.corrcoef(observed, predicted)[0, 1])
    return {
        "sample_count": n_samples,
        "rmse_c": round(rmse, 4),
        "mae_c": round(mae, 4),
        "bias_c": round(bias, 4),
        "correlation": round(corr, 4),
        "validation_type": "synthetic demonstration, not ARGO",
        "warning": "Do not report these values as real model accuracy."
    }
