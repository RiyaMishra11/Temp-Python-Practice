# 297 - Regression Baseline
from sklearn.datasets import fetch_california_housing
from sklearn.dummy import DummyRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
X,y=fetch_california_housing(return_X_y=True,as_frame=True)
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=0.25,random_state=42)
model=DummyRegressor(strategy="mean")
model.fit(Xtr,ytr)
pred=model.predict(Xte)
print("Baseline MAE:",round(mean_absolute_error(yte,pred),3))
print("Baseline RMSE:",round(mean_squared_error(yte,pred)**0.5,3))
print("Baseline R2:",round(r2_score(yte,pred),3))
print("First run may download the public California housing dataset.")
