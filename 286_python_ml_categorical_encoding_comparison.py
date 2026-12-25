# 286 - ML Categorical Encoding Comparison
import pandas as pd
from sklearn.preprocessing import OrdinalEncoder

df = pd.DataFrame({"city": ["Delhi", "Mumbai", "Pune", "Delhi", "Pune"],
                   "size": ["Small", "Medium", "Large", "Medium", "Small"]})
print("Original data:\n", df)
print("\nOne-hot encoded city:\n", pd.get_dummies(df["city"], prefix="city", dtype=int))
enc = OrdinalEncoder(categories=[["Small", "Medium", "Large"]])
df["size_ordinal"] = enc.fit_transform(df[["size"]]).astype(int)
print("\nOrdinal encoded size:\n", df[["size", "size_ordinal"]])
print("\nUse ordinal encoding only when categories have a meaningful order.")
