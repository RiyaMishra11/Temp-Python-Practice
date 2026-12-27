# 294 - Train/Test Numeric Range Audit
import pandas as pd
train=pd.DataFrame({"age":[18,22,27,35,42],"income":[20000,30000,45000,60000,80000]})
test=pd.DataFrame({"age":[24,39,58],"income":[35000,75000,140000]})
rows=[]
for c in train.select_dtypes(include="number").columns:
    lo,hi=train[c].min(),train[c].max()
    rows.append({"feature":c,"train_min":lo,"train_max":hi,"test_min":test[c].min(),"test_max":test[c].max(),"outside_train_range":int((~test[c].between(lo,hi)).sum())})
print(pd.DataFrame(rows).to_string(index=False))
print("Out-of-range values may indicate drift or valid new cases; investigate.")
