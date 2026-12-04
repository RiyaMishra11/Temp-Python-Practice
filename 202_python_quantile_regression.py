"""
202 - Quantile Regression
Estimate conditional quantiles instead of only the conditional mean.

Install:
    pip install numpy pandas matplotlib scikit-learn
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import QuantileRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_pinball_loss

def main():
    rng = np.random.default_rng(42)
    x = np.linspace(0, 10, 300)
    noise = rng.normal(0, 0.5 + 0.18 * x, size=x.size)
    y = 3 + 1.7 * x + noise
    X = x.reshape(-1, 1)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )

    quantiles = [0.1, 0.5, 0.9]
    models, scores = {}, {}
    for q in quantiles:
        model = QuantileRegressor(quantile=q, alpha=0.0, solver="highs")
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        models[q] = model
        scores[q] = mean_pinball_loss(y_test, pred, alpha=q)

    print("Pinball loss by quantile:")
    for q, score in scores.items():
        print(f"  q={q:.1f}: {score:.4f}")

    grid = np.linspace(X.min(), X.max(), 200).reshape(-1, 1)
    plt.scatter(X_test.ravel(), y_test, alpha=0.45, label="Test observations")
    for q, model in models.items():
        plt.plot(grid.ravel(), model.predict(grid), label=f"q={q:.1f}")
    plt.xlabel("Feature")
    plt.ylabel("Target")
    plt.title("Quantile Regression")
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
