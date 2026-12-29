# 302 - Classification Probability Audit
import numpy as np
import pandas as pd
probs=np.array([[.82,.18],[.25,.75],[.55,.45],[.10,.90],[.48,.52]])
names=["Class A","Class B"]
df=pd.DataFrame(probs,columns=names)
df["probability_sum"]=probs.sum(axis=1)
df["predicted_class"]=np.array(names)[probs.argmax(axis=1)]
df["confidence"]=probs.max(axis=1)
print(df.round(3).to_string(index=False))
print("Rows sum to one:",np.allclose(probs.sum(axis=1),1.0))
print("Review low-confidence predictions; do not treat them as certain.")
