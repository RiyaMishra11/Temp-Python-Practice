# 290 - ML Train/Test Feature Schema Check
import pandas as pd
train = pd.DataFrame({"age":[21,25,31],"income":[25000,40000,52000],"city":["Delhi","Pune","Mumbai"]})
test = pd.DataFrame({"age":[29,35],"income":[45000,61000],"city":["Delhi","Jaipur"]})
a, b = set(train.columns), set(test.columns)
print("Training columns:", sorted(a))
print("Test columns:", sorted(b))
print("Missing from test:", sorted(a-b))
print("Unexpected in test:", sorted(b-a))
if a != b:
    raise ValueError("Train/test feature columns do not match!")
print("Schema check passed.")
