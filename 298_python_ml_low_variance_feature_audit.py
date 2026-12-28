# 298 - ML Low Variance Feature Audit
import pandas as pd
from sklearn.feature_selection import VarianceThreshold
df=pd.DataFrame({"age":[20,21,22,23,24,25],"constant_flag":[1,1,1,1,1,1],"almost_constant":[0,0,0,0,0,1],"visits":[1,3,2,5,4,6]})
print("Feature variances:")
print(df.var().sort_values().to_string())
selector=VarianceThreshold(threshold=0.0).fit(df)
print("\nKept:",list(df.columns[selector.get_support()]))
print("Removed constant:",list(df.columns[~selector.get_support()]))
print("Fit feature selection on training data only.")
