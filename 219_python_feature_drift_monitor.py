"""219 - Monitor feature drift using Population Stability Index (PSI). Install: numpy scikit-learn"""
import numpy as np
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

def psi(reference, current, bins=10):
    edges = np.unique(np.quantile(reference, np.linspace(0, 1, bins + 1)))
    if len(edges) < 3:
        return 0.0
    edges[0], edges[-1] = -np.inf, np.inf
    a = np.histogram(reference, bins=edges)[0] / len(reference)
    b = np.histogram(current, bins=edges)[0] / len(current)
    a, b = np.clip(a, 1e-6, None), np.clip(b, 1e-6, None)
    return float(np.sum((b-a) * np.log(b/a)))

X, y = make_regression(n_samples=1500, n_features=8, noise=15, random_state=42)
Xtr, Xhold, ytr, yhold = train_test_split(X, y, test_size=.25, random_state=42)
model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1).fit(Xtr, ytr)
print("Reference holdout MAE:", round(mean_absolute_error(yhold, model.predict(Xhold)), 3))
rng = np.random.default_rng(7)
later_batch = Xhold.copy()
later_batch[:, 0] += rng.normal(1.5, .4, len(later_batch))
for j in range(X.shape[1]):
    score = psi(Xtr[:, j], later_batch[:, j])
    level = "large" if score >= .25 else "moderate" if score >= .1 else "small"
    print(f"Feature {j}: PSI={score:.4f} ({level} shift)")
print("PSI thresholds are indicative heuristics, not universal standards.")
