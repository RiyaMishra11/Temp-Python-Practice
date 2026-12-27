# 295 - Duplicate Feature Audit
import pandas as pd
df=pd.DataFrame({"age":[20,25,30,35],"customer_age":[20,25,30,35],"income":[25000,40000,55000,70000],"visits":[2,3,4,5]})
num=df.select_dtypes(include="number")
pairs=[]
cols=list(num.columns)
for i,a in enumerate(cols):
    for b in cols[i+1:]:
        if num[a].equals(num[b]):
            pairs.append((a,b))
print("Exact duplicate numeric feature pairs:",pairs or "None found")
print("Review feature meaning and correlations before removing columns.")
