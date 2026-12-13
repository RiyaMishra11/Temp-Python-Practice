import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score

def paired_bootstrap_difference(y_true, pred_a, pred_b, metric, n_boot=2000, seed=42):
    rng = np.random.default_rng(seed)
    y_true, pred_a, pred_b = map(np.asarray, (y_true, pred_a, pred_b))
    differences = np.empty(n_boot)
    for i in range(n_boot):
        idx = rng.integers(0, len(y_true), size=len(y_true))
        differences[i] = metric(y_true[idx], pred_a[idx]) - metric(y_true[idx], pred_b[idx])
    return {
        "mean_difference_A_minus_B": float(differences.mean()),
        "ci_2.5_percent": float(np.quantile(differences, 0.025)),
        "ci_97.5_percent": float(np.quantile(differences, 0.975)),
    }

def main():
    data = load_breast_cancer()
    X_train, X_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.25, random_state=42,
        stratify=data.target
    )
    model_a = RandomForestClassifier(n_estimators=250, random_state=42)
    model_b = ExtraTreesClassifier(n_estimators=250, random_state=42)
    model_a.fit(X_train, y_train)
    model_b.fit(X_train, y_train)
    pred_a, pred_b = model_a.predict(X_test), model_b.predict(X_test)

    report = pd.DataFrame([
        {"model": "Random Forest", "accuracy": accuracy_score(y_test, pred_a),
         "f1": f1_score(y_test, pred_a)},
        {"model": "Extra Trees", "accuracy": accuracy_score(y_test, pred_b),
         "f1": f1_score(y_test, pred_b)},
    ])
    print(report.to_string(index=False))
    result = paired_bootstrap_difference(y_test, pred_a, pred_b, accuracy_score)
    print("\\nPaired bootstrap accuracy difference (A - B):")
    for key, value in result.items():
        print(f"{key}: {value:.4f}")
    if result["ci_2.5_percent"] > 0:
        print("The interval favors Random Forest on this test sample.")
    elif result["ci_97.5_percent"] < 0:
        print("The interval favors Extra Trees on this test sample.")
    else:
        print("The interval includes zero; evidence of a difference is inconclusive.")

if __name__ == "__main__":
    main()
