"""235: Track regression experiments using local MLflow.
Install: pip install mlflow scikit-learn
Run: python 235_python_mlflow_experiment_tracking.py
Then run: mlflow ui
"""
import mlflow
import mlflow.sklearn
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def main():
    data = load_diabetes()
    Xtr, Xte, ytr, yte = train_test_split(data.data, data.target, test_size=.2, random_state=42)
    mlflow.set_experiment("python-regression-experiments")
    with mlflow.start_run(run_name="random-forest-baseline"):
        model = RandomForestRegressor(n_estimators=160, max_depth=8, random_state=42).fit(Xtr, ytr)
        pred = model.predict(Xte)
        metrics = {"mae": mean_absolute_error(yte, pred),
                   "rmse": mean_squared_error(yte, pred) ** .5,
                   "r2": r2_score(yte, pred)}
        mlflow.log_params({"model": "RandomForestRegressor", "n_estimators": 160, "max_depth": 8})
        mlflow.log_metrics(metrics)
        mlflow.sklearn.log_model(model, name="diabetes_regression_model")
        print("Logged metrics:", metrics)
        print("Run ID:", mlflow.active_run().info.run_id)

if __name__ == "__main__":
    main()
