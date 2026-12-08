"""221 - Analyze regression errors across target segments.
Install: numpy pandas matplotlib scikit-learn
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import make_regression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

X, y = make_regression(n_samples=1400, n_features=6, noise=25, random_state=42)
rng = np.random.default_rng(10)
y = y + rng.normal(0, .15*np.abs(y)+5, len(y))
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.25, random_state=42)
model = RandomForestRegressor(n_estimators=120, min_samples_leaf=3, random_state=42, n_jobs=-1).fit(Xtr, ytr)
pred = model.predict(Xte)
df = pd.DataFrame({"actual": yte, "absolute_error": np.abs(yte-pred)})
df["segment"] = pd.qcut(df["actual"], q=4, duplicates="drop")
summary = df.groupby("segment", observed=True).agg(
    rows=("absolute_error", "size"),
    mean_absolute_error=("absolute_error", "mean"),
    median_absolute_error=("absolute_error", "median")
).reset_index()
print(summary.to_string(index=False))
summary.plot(x="segment", y="mean_absolute_error", kind="bar", legend=False)
plt.ylabel("Mean absolute error"); plt.xlabel("Actual target segment")
plt.title("Regression Error by Segment"); plt.xticks(rotation=25, ha="right")
plt.tight_layout(); plt.show()
