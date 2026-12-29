# 303 - Regression Prediction Error Audit
import pandas as pd
from sklearn.metrics import mean_absolute_error,mean_squared_error
actual=pd.Series([120,150,180,200,240,270])
pred=pd.Series([125,142,190,188,230,290])
err=pred-actual
df=pd.DataFrame({"actual":actual,"predicted":pred,"error":err,"absolute_error":err.abs(),"squared_error":err**2})
print(df.to_string(index=False))
print("MAE:",round(mean_absolute_error(actual,pred),2))
print("RMSE:",round(mean_squared_error(actual,pred)**.5,2))
print("Mean error (bias):",round(err.mean(),2))
