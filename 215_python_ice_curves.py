"""215 - ICE curves with a partial-dependence average. Install: scikit-learn matplotlib"""
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import PartialDependenceDisplay
from sklearn.model_selection import train_test_split

d = fetch_california_housing()
Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, test_size=.2, random_state=42)
m = RandomForestRegressor(n_estimators=100, min_samples_leaf=3, random_state=42, n_jobs=-1).fit(Xtr, ytr)
print("Test R2:", round(m.score(Xte, yte), 4))
idx = list(d.feature_names).index("MedInc")
PartialDependenceDisplay.from_estimator(
    m, Xtr, [idx], feature_names=list(d.feature_names), kind="both",
    subsample=80, grid_resolution=25, random_state=42
)
plt.suptitle("ICE Curves and Partial Dependence: MedInc")
plt.tight_layout()
plt.show()
