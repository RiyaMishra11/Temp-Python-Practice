"""207 - Random Forest Hyperparameter Tuning
Install: pip install scikit-learn scipy
"""
from scipy.stats import randint
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.metrics import mean_absolute_error, r2_score

d = load_diabetes()
Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, test_size=.2, random_state=42)
search = RandomizedSearchCV(
    RandomForestRegressor(random_state=42, n_jobs=-1),
    {"n_estimators": randint(100, 401), "max_depth": [None, 5, 10, 15],
     "min_samples_split": randint(2, 12), "min_samples_leaf": randint(1, 6)},
    n_iter=20, cv=5, scoring="neg_mean_absolute_error", random_state=42, n_jobs=-1
)
search.fit(Xtr, ytr)
p = search.best_estimator_.predict(Xte)
print("Best parameters:", search.best_params_)
print("CV MAE:", -search.best_score_)
print("Test MAE:", mean_absolute_error(yte, p))
print("Test R2:", r2_score(yte, p))
