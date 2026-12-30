"""307 - ML Feature Importance Rank Stability
Compare feature-importance rankings across repeated model fits.
"""
import pandas as pd
from scipy.stats import spearmanr
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier

def main():
    X, y = make_classification(
        n_samples=700, n_features=10, n_informative=5,
        n_redundant=2, random_state=42
    )
    X = pd.DataFrame(X, columns=[f"feature_{i}" for i in range(X.shape[1])])
    rankings = []
    for seed in [11, 22, 33, 44, 55]:
        model = RandomForestClassifier(n_estimators=150, random_state=seed)
        model.fit(X, y)
        rankings.append(pd.Series(model.feature_importances_, index=X.columns))
    importance = pd.concat(rankings, axis=1)
    importance.columns = [f"run_{i}" for i in range(1, 6)]
    average = importance.mean(axis=1).sort_values(ascending=False)
    print("Average feature importance")
    print(average.round(4))
    print("\nSpearman rank correlation between runs")
    for i in range(len(rankings)):
        for j in range(i + 1, len(rankings)):
            corr = spearmanr(rankings[i].rank(), rankings[j].rank()).statistic
            print(f"Run {i+1} vs {j+1}: {corr:.3f}")

if __name__ == "__main__":
    main()
