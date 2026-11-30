"""
203 - Robust Regression Comparison
Compare ordinary linear regression with Huber, RANSAC, and Theil-Sen.

Install:
    pip install numpy matplotlib scikit-learn
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import (
    LinearRegression, HuberRegressor, RANSACRegressor, TheilSenRegressor
)
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(42)
X = rng.uniform(0, 10, size=(250, 1))
y = 4 + 2.5 * X.ravel() + rng.normal(0, 1, 250)

# Add a small number of unusual target values to demonstrate robustness.
outlier_ids = rng.choice(len(y), size=12, replace=False)
y[outlier_ids] += rng.normal(18, 4, size=len(outlier_ids))

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)
models = {
    "Linear Regression": LinearRegression(),
    "Huber": HuberRegressor(),
    "RANSAC": RANSACRegressor(random_state=42),
    "Theil-Sen": TheilSenRegressor(random_state=42),
}

for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print(f"{name:20s} MAE={mean_absolute_error(y_test, pred):.3f} "
          f"RMSE={mean_squared_error(y_test, pred) ** 0.5:.3f}")

grid = np.linspace(X.min(), X.max(), 200).reshape(-1, 1)
plt.scatter(X, y, alpha=0.4, label="Data (including outliers)")
for name, model in models.items():
    plt.plot(grid, model.predict(grid), label=name)
plt.xlabel("Feature")
plt.ylabel("Target")
plt.title("Robust Regression Models")
plt.legend()
plt.tight_layout()
plt.show()
