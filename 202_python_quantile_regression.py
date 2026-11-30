"""
202 - Quantile Regression
Estimate conditional quantiles (such as the median and 90th percentile).

Install:
    pip install numpy pandas scikit-learn matplotlib
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import QuantileRegressor
from sklearn.metrics import mean_pinball_loss
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(42)
X = rng.uniform(0, 10, size=(300, 1))
noise = rng.normal(0, 1 + 0.25 * X.ravel(), size=300)
y = 3 + 2 * X.ravel() + noise

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)
quantiles = [0.1, 0.5, 0.9]
models = {}

for q in quantiles:
    model = QuantileRegressor(quantile=q, alpha=0.0, solver="highs")
    model.fit(X_train, y_train)
    prediction = model.predict(X_test)
    models[q] = model
    print(f"Quantile {q:.1f} | pinball loss: "
          f"{mean_pinball_loss(y_test, prediction, alpha=q):.3f}")

grid = np.linspace(X.min(), X.max(), 200).reshape(-1, 1)
plt.scatter(X, y, alpha=0.35, label="Observed data")
for q, model in models.items():
    plt.plot(grid, model.predict(grid), label=f"Quantile {q:.1f}")
plt.xlabel("Feature")
plt.ylabel("Target")
plt.title("Quantile Regression")
plt.legend()
plt.tight_layout()
plt.show()
