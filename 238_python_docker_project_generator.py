from pathlib import Path

PROJECT = Path("sklearn_api_project")

FILES = {
    "app.py": '''
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="Scikit-learn Prediction API")
model = joblib.load("model.joblib")

class PredictionInput(BaseModel):
    features: list[float]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(payload: PredictionInput):
    values = np.asarray(payload.features, dtype=float).reshape(1, -1)
    return {"prediction": model.predict(values).tolist()}
''',
    "requirements.txt": "fastapi>=0.110\\nuvicorn[standard]>=0.27\\nscikit-learn>=1.4\\njoblib>=1.3\\nnumpy>=1.26\\n",
    "Dockerfile": 'FROM python:3.11-slim\\nWORKDIR /app\\nCOPY requirements.txt .\\nRUN pip install --no-cache-dir -r requirements.txt\\nCOPY . .\\nEXPOSE 8000\\nCMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]\\n',
    ".dockerignore": "__pycache__/\\n*.py[cod]\\n.venv/\\n.git/\\n"
}

def main():
    PROJECT.mkdir(exist_ok=True)
    for filename, content in FILES.items():
        (PROJECT / filename).write_text(content.lstrip(), encoding="utf-8")
    print("Deployment template created:", PROJECT.resolve())
    print("Add a compatible model.joblib, then run:")
    print("docker build -t sklearn-api .")
    print("docker run -p 8000:8000 sklearn-api")

if __name__ == "__main__":
    main()
