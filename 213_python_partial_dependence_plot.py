"""213 - Partial dependence plots for regression.
Install: pip install scikit-learn matplotlib
"""
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import PartialDependenceDisplay
from sklearn.model_selection import train_test_split

data = fetch_california_housing()
X_train, X_test, y_train, y_test = train_test_split(data.data, data.target, test_size=0.2, random_state=42)
model = RandomForestRegressor(n_estimators=120, min_samples_leaf=3, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)
print("Test R2:", round(model.score(X_test, y_test), 4))
features = ["MedInc", "AveRooms", "HouseAge"]
PartialDependenceDisplay.from_estimator(model, X_train, features,
                                        feature_names=list(data.feature_names),
                                        grid_resolution=25)
plt.suptitle("Partial Dependence for Selected Features")
plt.tight_layout()
plt.show()
