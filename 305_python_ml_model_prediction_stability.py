# 305 - ML Model Prediction Stability
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
X,y=load_iris(return_X_y=True)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
rows=[]
for seed in [11,22,33,44,55]:
    model=RandomForestClassifier(n_estimators=100,random_state=seed)
    model.fit(Xtr,ytr)
    rows.append({"seed":seed,"accuracy":accuracy_score(yte,model.predict(Xte))})
report=pd.DataFrame(rows)
print(report.to_string(index=False))
print("Mean accuracy:",round(report.accuracy.mean(),3))
print("Accuracy standard deviation:",round(report.accuracy.std(),3))
print("Variation across seeds can reveal model sensitivity.")
