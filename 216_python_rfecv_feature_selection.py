"""216 - Recursive feature elimination with cross-validation. Install: scikit-learn pandas matplotlib"""
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.feature_selection import RFECV
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

d = fetch_california_housing()
X = pd.DataFrame(d.data, columns=d.feature_names)
Xtr, Xte, ytr, yte = train_test_split(X, d.target, test_size=.2, random_state=42)
est = make_pipeline(StandardScaler(), Ridge(alpha=1))
selector = RFECV(estimator=est, step=1, cv=KFold(5, shuffle=True, random_state=42),
                 scoring="neg_mean_absolute_error", min_features_to_select=2, n_jobs=-1)
selector.fit(Xtr, ytr)
chosen = X.columns[selector.support_].tolist()
print("Selected features:", chosen)
print("Selected feature count:", selector.n_features_)
print("Test R2:", round(selector.estimator_.score(Xte.loc[:, chosen], yte), 4))
scores = -selector.cv_results_["mean_test_score"]
plt.plot(range(1, len(scores)+1), scores, marker="o")
plt.xlabel("Number of features")
plt.ylabel("Cross-validation MAE")
plt.title("RFECV Feature Selection")
plt.tight_layout()
plt.show()
