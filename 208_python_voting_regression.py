"""208 - Voting Regression: average predictions from multiple models.
Install: pip install scikit-learn
"""
from sklearn.datasets import make_friedman1
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor, HistGradientBoostingRegressor, VotingRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = make_friedman1(n_samples=2000, n_features=10, noise=1.5, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
models = [
    ("forest", RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)),
    ("extra_trees", ExtraTreesRegressor(n_estimators=100, random_state=42, n_jobs=-1)),
    ("hist_gradient", HistGradientBoostingRegressor(max_iter=150, random_state=42)),
    ("ridge", make_pipeline(StandardScaler(), Ridge(alpha=5))),
]
ensemble = VotingRegressor(estimators=models, n_jobs=-1)
ensemble.fit(X_train, y_train)
pred = ensemble.predict(X_test)
print("Voting Regression")
print("MAE:", mean_absolute_error(y_test, pred))
print("RMSE:", mean_squared_error(y_test, pred) ** 0.5)
print("R2:", r2_score(y_test, pred))
