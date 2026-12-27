# 296 - Classification Baseline
from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,classification_report
X,y=load_breast_cancer(return_X_y=True)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.25,random_state=42,stratify=y)
model=DummyClassifier(strategy="most_frequent")
model.fit(Xtr,ytr)
pred=model.predict(Xte)
print("Baseline accuracy:",round(accuracy_score(yte,pred),3))
print(classification_report(yte,pred,zero_division=0))
print("Compare future classifiers against this simple baseline.")
