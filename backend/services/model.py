import numpy as np
from functools import lru_cache
from sklearn.ensemble import RandomForestRegressor

@lru_cache(maxsize=1)
def get_model():
    """
    Reproducible demonstration model trained on generated relationships.
    Replace with a model trained on GLORYS and evaluated on independent ARGO data.
    """
    rng = np.random.default_rng(42)
    n = 6000
    sst = rng.uniform(24, 32, n)
    ssh = rng.uniform(-0.5, 0.6, n)
    chl = rng.uniform(0.05, 1.5, n)
    sss = rng.uniform(31, 37, n)
    depth = rng.choice([50, 100, 150, 200], n)
    target = (
        sst - 0.025 * depth - 1.1 * chl + 1.5 * ssh
        - 0.28 * (sss - 34) + rng.normal(0, 0.20, n)
    )
    X = np.column_stack([sst, ssh, chl, sss, depth])
    model = RandomForestRegressor(
        n_estimators=120, max_depth=14, random_state=42, n_jobs=-1
    )
    model.fit(X, target)
    return model

def predict_temperature(sst, ssh, chl, sss, depth):
    model = get_model()
    x = np.array([[sst, ssh, chl, sss, depth]])
    individual = np.array([tree.predict(x)[0] for tree in model.estimators_])
    return float(individual.mean()), float(individual.std())
