'''211 - Voting Regression | pip install scikit-learn'''
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor, VotingRegressor
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

d = load_diabetes()
Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, test_size=.2, random_state=42)
model = VotingRegressor([
    ('ridge', make_pipeline(StandardScaler(), Ridge())),
    ('rf', RandomForestRegressor(n_estimators=120, random_state=42)),
    ('extra', ExtraTreesRegressor(n_estimators=120, random_state=42))
])
model.fit(Xtr, ytr)
p = model.predict(Xte)
print('MAE:', mean_absolute_error(yte, p))
print('RMSE:', mean_squared_error(yte, p) ** .5)
print('R2:', r2_score(yte, p))
