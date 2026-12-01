"""208 - Feature Selection for Regression
Install: pip install pandas scikit-learn
"""
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.feature_selection import SelectKBest, f_regression, SelectFromModel
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

d = fetch_california_housing()
X = pd.DataFrame(d.data, columns=d.feature_names)
Xtr, Xte, ytr, yte = train_test_split(X, d.target, test_size=.2, random_state=42)
selectors = {
    "F-test top 5": SelectKBest(f_regression, k=5),
    "Forest importance": SelectFromModel(RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1))
}
for name, selector in selectors.items():
    selector.fit(Xtr, ytr)
    cols = Xtr.columns[selector.get_support()]
    model = Ridge()
    model.fit(selector.transform(Xtr), ytr)
    pred = model.predict(selector.transform(Xte))
    print("\\n", name, "selected:", list(cols))
    print("MAE:", mean_absolute_error(yte, pred), "R2:", r2_score(yte, pred))
