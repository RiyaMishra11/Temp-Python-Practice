"""206 - Gradient Boosting Regression
Install: pip install scikit-learn
"""
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

d = fetch_california_housing()
Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, test_size=.2, random_state=42)
m = HistGradientBoostingRegressor(learning_rate=.08, max_iter=250, max_leaf_nodes=25, random_state=42)
m.fit(Xtr, ytr)
p = m.predict(Xte)
print("MAE:", mean_absolute_error(yte, p))
print("RMSE:", mean_squared_error(yte, p) ** .5)
print("R2:", r2_score(yte, p))
