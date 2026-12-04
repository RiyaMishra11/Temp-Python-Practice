"""
203 - Robust Regression Comparison
Compare ordinary least squares with Huber, RANSAC and Theil-Sen regression.

Install:
    pip install numpy matplotlib scikit-learn
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression, HuberRegressor, RANSACRegressor, TheilSenRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

def main():
    rng = np.random.default_rng(21)
    X = np.linspace(0, 10, 220).reshape(-1, 1)
    y = 4 + 2.2 * X.ravel() + rng.normal(0, 1.0, len(X))
    outlier_ids = rng.choice(len(X), size=18, replace=False)
    y[outlier_ids] += rng.choice([-1, 1], size=len(outlier_ids)) * rng.uniform(12, 20, len(outlier_ids))

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )
    models = {
        "Linear": LinearRegression(),
        "Huber": HuberRegressor(),
        "RANSAC": RANSACRegressor(random_state=42),
        "Theil-Sen": TheilSenRegressor(random_state=42),
    }

    rows = []
    for name, model in models.items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        rows.append({
            "Model": name,
            "MAE": mean_absolute_error(y_test, pred),
            "RMSE": mean_squared_error(y_test, pred) ** 0.5,
            "R2": r2_score(y_test, pred),
        })
    print("Test-set comparison:")
    for row in sorted(rows, key=lambda r: r["MAE"]):
        print(f'{row["Model"]:10s} MAE={row["MAE"]:.3f}  RMSE={row["RMSE"]:.3f}  R2={row["R2"]:.3f}')

    grid = np.linspace(X.min(), X.max(), 200).reshape(-1, 1)
    plt.scatter(X, y, s=18, alpha=0.5, label="Data (with outliers)")
    for name, model in models.items():
        plt.plot(grid, model.predict(grid), label=name)
    plt.xlabel("Feature")
    plt.ylabel("Target")
    plt.title("Robust Regression Models")
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
