"""309 - ML Regression Prediction Drift Check
Compare reference and recent prediction distributions using PSI.
"""
import numpy as np
from sklearn.datasets import make_regression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

def population_stability_index(reference, current, bins=10):
    edges = np.unique(np.quantile(reference, np.linspace(0, 1, bins + 1)))
    if len(edges) < 3:
        return float("nan")
    edges[0], edges[-1] = -np.inf, np.inf
    ref_counts, _ = np.histogram(reference, bins=edges)
    cur_counts, _ = np.histogram(current, bins=edges)
    ref_pct = np.clip(ref_counts / len(reference), 1e-6, None)
    cur_pct = np.clip(cur_counts / len(current), 1e-6, None)
    return float(np.sum((cur_pct - ref_pct) * np.log(cur_pct / ref_pct)))

def main():
    X, y = make_regression(n_samples=900, n_features=7, noise=15, random_state=42)
    X_train, X_holdout, y_train, _ = train_test_split(
        X, y, test_size=0.3, random_state=42
    )
    model = RandomForestRegressor(n_estimators=120, random_state=42)
    model.fit(X_train, y_train)
    reference = model.predict(X_holdout[:120])
    recent = model.predict(X_holdout[120:])
    psi = population_stability_index(reference, recent)
    print(f"Reference prediction mean: {reference.mean():.2f}")
    print(f"Recent prediction mean:    {recent.mean():.2f}")
    print(f"Prediction PSI:            {psi:.4f}")
    print("Interpretation: PSI is a screening signal; investigate context before concluding drift.")

if __name__ == "__main__":
    main()
