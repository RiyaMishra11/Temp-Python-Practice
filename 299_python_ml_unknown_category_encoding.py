# 299 - ML Unknown Category Encoding
import pandas as pd
from sklearn.preprocessing import OneHotEncoder
train=pd.DataFrame({"city":["Delhi","Mumbai","Pune","Delhi"]})
new=pd.DataFrame({"city":["Delhi","Jaipur"]})
encoder=OneHotEncoder(handle_unknown="ignore",sparse_output=False)
train_values=encoder.fit_transform(train[["city"]])
new_values=encoder.transform(new[["city"]])
cols=encoder.get_feature_names_out(["city"])
print("Categories:",encoder.categories_)
print("\nTraining encoding:")
print(pd.DataFrame(train_values,columns=cols))
print("\nNew data, including unseen category:")
print(pd.DataFrame(new_values,columns=cols))
