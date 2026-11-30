"""
205 - Time-Series Regression with Lag Features
Build lagged predictors and evaluate chronologically (no random shuffling).

Install:
    pip install numpy pandas matplotlib scikit-learn
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(42)
dates = pd.date_range("2020-01-01", periods=420, freq="D")
trend = np.linspace(20, 35, len(dates))
seasonality = 5 * np.sin(2 * np.pi * np.arange(len(dates)) / 30)
series = trend + seasonality + rng.normal(0, 1.2, len(dates))
df = pd.DataFrame({"date": dates, "value": series})

# Predict the next day's value from the previous 1, 2, 7, and 14 days.
for lag in [1, 2, 7, 14]:
    df[f"lag_{lag}"] = df["value"].shift(lag)
df = df.dropna().reset_index(drop=True)

feature_cols = [f"lag_{lag}" for lag in [1, 2, 7, 14]]
X, y = df[feature_cols], df["value"]

# Keep the latest 20% as a future holdout set.
split = int(len(df) * 0.8)
X_train, X_test = X.iloc[:split], X.iloc[split:]
y_train, y_test = y.iloc[:split], y.iloc[split:]
dates_test = df["date"].iloc[split:]

model = make_pipeline(StandardScaler(), Ridge(alpha=1.0))
model.fit(X_train, y_train)
pred = model.predict(X_test)

mae = mean_absolute_error(y_test, pred)
rmse = mean_squared_error(y_test, pred) ** 0.5
print(f"Chronological holdout MAE:  {mae:.3f}")
print(f"Chronological holdout RMSE: {rmse:.3f}")

plt.figure(figsize=(11, 5))
plt.plot(dates_test, y_test, label="Actual")
plt.plot(dates_test, pred, label="Predicted")
plt.xlabel("Date")
plt.ylabel("Value")
plt.title("Time-Series Regression with Lag Features")
plt.legend()
plt.tight_layout()
plt.show()
