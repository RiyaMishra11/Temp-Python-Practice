# 304 - Cross-Validation Score Audit
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score,StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
X,y=load_iris(return_X_y=True)
cv=StratifiedKFold(n_splits=5,shuffle=True,random_state=42)
model=make_pipeline(StandardScaler(),LogisticRegression(max_iter=1000))
scores=cross_val_score(model,X,y,cv=cv,scoring="accuracy")
print(pd.DataFrame({"fold":range(1,6),"accuracy":scores}).to_string(index=False))
print("Mean accuracy:",round(scores.mean(),3))
print("Standard deviation:",round(scores.std(),3))
