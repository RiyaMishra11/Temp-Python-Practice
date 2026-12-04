"""
205 - Time-Series Regression with Lag Features
Create lag/rolling predictors and evaluate with a chronological split.

Install:
    pip install numpy pandas matplotlib scikit-learn
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import TimeSeriesSplit, cross_val_score

def main():
    rng = np.random.default_rng(7)
    dates = pd.date_range("2020-01-01", periods=500, freq="D")
    t = np.arange(len(dates))
    values = 30 + 0.035 * t + 7 * np.sin(2 * np.pi * t / 7) + rng.normal(0, 2, len(t))
    series = pd.Series(values, index=dates, name="value")

    frame = pd.DataFrame({"target": series})
    for lag in [1, 2, 7, 14]:
        frame[f"lag_{lag}"] = series.shift(lag)
    frame["rolling_mean_7"] = series.shift(1).rolling(7).mean()
    frame["day_of_week"] = frame.index.dayofweek
    frame = frame.dropna()

    split = int(len(frame) * 0.8)
    train, test = frame.iloc[:split], frame.iloc[split:]
    X_train, y_train = train.drop(columns="target"), train["target"]
    X_test, y_test = test.drop(columns="target"), test["target"]

    model = RandomForestRegressor(n_estimators=250, min_samples_leaf=2, random_state=42)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, pred)
    rmse = mean_squared_error(y_test, pred) ** 0.5
    print(f"Chronological holdout MAE:  {mae:.3f}")
    print(f"Chronological holdout RMSE: {rmse:.3f}")

    # Expanding-window CV keeps validation observations after training observations.
    tscv = TimeSeriesSplit(n_splits=5)
    cv_scores = cross_val_score(
        model, frame.drop(columns="target"), frame["target"],
        cv=tscv, scoring="neg_mean_absolute_error"
    )
    print(f"TimeSeriesSplit MAE: {-cv_scores.mean():.3f} +/- {cv_scores.std():.3f}")

    plt.figure(figsize=(10, 4))
    plt.plot(y_test.index, y_test, label="Actual")
    plt.plot(y_test.index, pred, label="Predicted")
    plt.title("Time-Series Regression: Actual vs Predicted")
    plt.xlabel("Date")
    plt.ylabel("Value")
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
