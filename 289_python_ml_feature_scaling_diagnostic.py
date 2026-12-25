# 289 - ML Feature Scaling Diagnostic
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler

df = pd.DataFrame({"age": [18, 25, 32, 45, 60],
                   "annual_income": [180000, 350000, 520000, 900000, 1500000],
                   "visits_per_month": [1, 3, 4, 7, 10]})
print("Original ranges:\n", df.agg(["min", "max"]).T)
standard = pd.DataFrame(StandardScaler().fit_transform(df), columns=df.columns)
minmax = pd.DataFrame(MinMaxScaler().fit_transform(df), columns=df.columns)
print("\nStandardScaler output:\n", standard.round(2))
print("\nMinMaxScaler output:\n", minmax.round(2))
print("\nFit scalers on training data only; then transform validation/test data.")
