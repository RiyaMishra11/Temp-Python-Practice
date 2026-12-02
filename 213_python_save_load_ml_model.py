'''213 - Save and Load an ML Model | pip install scikit-learn joblib'''
from pathlib import Path
import joblib
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

d = load_diabetes()
Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, test_size=.2, random_state=42)
model = RandomForestRegressor(n_estimators=150, random_state=42)
model.fit(Xtr, ytr)

path = Path('diabetes_random_forest.joblib')
joblib.dump(model, path)
loaded = joblib.load(path)
pred = loaded.predict(Xte)
print('Saved model:', path.resolve())
print('Test MAE:', round(mean_absolute_error(yte, pred), 3))
print('First 5 predictions:', np.round(pred[:5], 2).tolist())
