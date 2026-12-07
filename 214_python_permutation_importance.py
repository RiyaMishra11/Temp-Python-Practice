"""214 - Permutation importance for regression. Install: scikit-learn pandas matplotlib"""
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

d = fetch_california_housing()
X = pd.DataFrame(d.data, columns=d.feature_names)
Xtr, Xte, ytr, yte = train_test_split(X, d.target, test_size=.2, random_state=42)
m = RandomForestRegressor(n_estimators=120, min_samples_leaf=2, random_state=42, n_jobs=-1).fit(Xtr, ytr)
print("Test R2:", round(m.score(Xte, yte), 4))
r = permutation_importance(m, Xte, yte, n_repeats=8, random_state=42, n_jobs=-1)
out = pd.DataFrame({"feature": X.columns, "importance": r.importances_mean, "std": r.importances_std}).sort_values("importance", ascending=False)
print(out.to_string(index=False))
out.sort_values("importance").plot.barh(x="feature", y="importance", xerr="std", legend=False)
plt.title("Permutation Feature Importance")
plt.tight_layout()
plt.show()
