"""209 - Regression Learning Curve
Install: pip install matplotlib scikit-learn
"""
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Ridge
from sklearn.model_selection import learning_curve, KFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

d = load_diabetes()
model = make_pipeline(StandardScaler(), Ridge(alpha=1.0))
sizes, train, valid = learning_curve(
    model, d.data, d.target, cv=KFold(5, shuffle=True, random_state=42),
    train_sizes=[.1, .2, .35, .5, .7, 1.0],
    scoring="neg_mean_absolute_error", n_jobs=-1
)
plt.plot(sizes, -train.mean(axis=1), marker="o", label="Training MAE")
plt.plot(sizes, -valid.mean(axis=1), marker="o", label="Validation MAE")
plt.xlabel("Training examples")
plt.ylabel("Mean Absolute Error")
plt.title("Ridge Regression Learning Curve")
plt.legend()
plt.tight_layout()
plt.show()
