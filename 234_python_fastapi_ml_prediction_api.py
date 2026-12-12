"""234: FastAPI prediction API for an Iris classifier.
Install: pip install scikit-learn fastapi uvicorn
Run: uvicorn 234_python_fastapi_ml_prediction_api:app --reload
"""
from fastapi import FastAPI
from pydantic import BaseModel, Field
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

data = load_iris()
model = RandomForestClassifier(n_estimators=120, random_state=42).fit(data.data, data.target)
app = FastAPI(title="Iris ML Prediction API")

class IrisInput(BaseModel):
    sepal_length: float = Field(gt=0)
    sepal_width: float = Field(gt=0)
    petal_length: float = Field(gt=0)
    petal_width: float = Field(gt=0)

@app.get("/")
def home():
    return {"message": "Iris prediction API is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(item: IrisInput):
    row = [[item.sepal_length, item.sepal_width, item.petal_length, item.petal_width]]
    class_id = int(model.predict(row)[0])
    probs = model.predict_proba(row)[0]
    return {"class_id": class_id, "class_name": data.target_names[class_id],
            "probabilities": {name: round(float(p), 4) for name, p in zip(data.target_names, probs)}}
