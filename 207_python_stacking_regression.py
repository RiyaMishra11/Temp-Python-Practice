"""207 - Stacking Regression.
Install: pip install scikit-learn
Downloads California Housing data on first run.
"""
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor, StackingRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

data = fetch_california_housing()
X_train, X_test, y_train, y_test = train_test_split(data.data, data.target, test_size=0.2, random_state=42)
estimators = [
    ("forest", RandomForestRegressor(n_estimators=100, min_samples_leaf=2, random_state=42, n_jobs=-1)),
    ("extra_trees", ExtraTreesRegressor(n_estimators=100, min_samples_leaf=2, random_state=42, n_jobs=-1)),
    ("ridge", make_pipeline(StandardScaler(), Ridge(alpha=2))),
]
model = StackingRegressor(estimators=estimators, final_estimator=Ridge(), cv=5, n_jobs=-1)
model.fit(X_train, y_train)
pred = model.predict(X_test)
print("Stacking Regression")
print("MAE:", mean_absolute_error(y_test, pred))
print("RMSE:", mean_squared_error(y_test, pred) ** 0.5)
print("R2:", r2_score(y_test, pred))
