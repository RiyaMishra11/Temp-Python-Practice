"""210 - CatBoost regression with categorical columns.
Install: pip install catboost pandas scikit-learn
"""
import pandas as pd
from catboost import CatBoostRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

df = pd.DataFrame({
    "area": [650,800,900,1100,1250,1400,1550,1700,1850,2000,2150,2300,2450,2600,2750,2900],
    "bedrooms": [1,2,2,2,3,3,3,3,4,4,4,5,4,5,5,5],
    "location": ["A","B","A","C","B","A","C","B","A","C","B","A","C","B","A","C"],
    "type": ["Flat","Flat","House","Flat","House","Flat","House","Flat","House","Flat","House","House","Flat","House","Flat","House"],
    "price": [32,40,48,55,63,68,78,82,96,105,115,130,118,145,138,160]
})
X, y = df.drop(columns="price"), df["price"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
model = CatBoostRegressor(iterations=300, depth=4, learning_rate=0.04, verbose=False, random_seed=42)
model.fit(X_train, y_train, cat_features=["location", "type"])
pred = model.predict(X_test)
print("MAE:", mean_absolute_error(y_test, pred))
print("RMSE:", mean_squared_error(y_test, pred) ** 0.5)
print("R2:", r2_score(y_test, pred))
print("Feature importance:", dict(zip(X.columns, model.feature_importances_.round(2))))
