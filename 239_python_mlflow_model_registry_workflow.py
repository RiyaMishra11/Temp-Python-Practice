import os
import mlflow
import mlflow.sklearn
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score
from mlflow.models import infer_signature

TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "http://127.0.0.1:5000")
EXPERIMENT = "model-registry-demo"
MODEL_NAME = "breast-cancer-classifier"

def main():
    mlflow.set_tracking_uri(TRACKING_URI)
    mlflow.set_experiment(EXPERIMENT)
    data = load_breast_cancer(as_frame=True)
    X_train, X_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.2, random_state=42,
        stratify=data.target
    )
    model = RandomForestClassifier(n_estimators=200, max_depth=8, random_state=42)

    with mlflow.start_run() as run:
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)
        accuracy = accuracy_score(y_test, predictions)
        f1 = f1_score(y_test, predictions)
        mlflow.log_params({"n_estimators": 200, "max_depth": 8, "random_state": 42})
        mlflow.log_metrics({"accuracy": accuracy, "f1_score": f1})
        signature = infer_signature(X_train, model.predict(X_train))
        info = mlflow.sklearn.log_model(
            model, artifact_path="classifier", signature=signature,
            input_example=X_train.head(3), registered_model_name=MODEL_NAME
        )
        print("Run ID:", run.info.run_id)
        print(f"Accuracy={accuracy:.4f}, F1={f1:.4f}")
        print("Model URI:", info.model_uri)

    client = mlflow.tracking.MlflowClient()
    for version in client.search_model_versions(f"name='{MODEL_NAME}'"):
        print(f"Version {version.version}: stage={version.current_stage}, run={version.run_id}")

if __name__ == "__main__":
    main()
