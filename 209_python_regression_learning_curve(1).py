"""209 - Regression Learning Curve.
Install: pip install numpy matplotlib scikit-learn
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_regression
from sklearn.linear_model import Ridge
from sklearn.model_selection import learning_curve, KFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = make_regression(n_samples=1400, n_features=18, noise=22, random_state=42)
model = make_pipeline(StandardScaler(), Ridge(alpha=8))
cv = KFold(n_splits=5, shuffle=True, random_state=42)
sizes, train_scores, valid_scores = learning_curve(
    model, X, y, train_sizes=np.linspace(0.1, 1.0, 8),
    cv=cv, scoring="neg_root_mean_squared_error", n_jobs=-1
)
train_rmse = -train_scores.mean(axis=1)
valid_rmse = -valid_scores.mean(axis=1)
print("Training size | Train RMSE | Validation RMSE")
for n, tr, va in zip(sizes, train_rmse, valid_rmse):
    print(f"{n:13d} | {tr:10.3f} | {va:15.3f}")
plt.plot(sizes, train_rmse, marker="o", label="Training RMSE")
plt.plot(sizes, valid_rmse, marker="o", label="Validation RMSE")
plt.xlabel("Training examples")
plt.ylabel("RMSE (lower is better)")
plt.title("Regression Learning Curve")
plt.legend()
plt.tight_layout()
plt.show()
