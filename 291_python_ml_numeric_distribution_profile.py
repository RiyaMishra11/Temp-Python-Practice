# 291 - ML Numeric Feature Distribution Profile
import pandas as pd
df = pd.DataFrame({"age":[19,22,25,28,31,35,42,50],
                   "monthly_spend":[1200,1500,1800,2100,2600,3000,4200,9000],
                   "study_hours":[1,2,2,3,4,4,5,6]})
report = df.describe().T
report["median"] = df.median()
report["skewness"] = df.skew()
report["missing_values"] = df.isna().sum()
print(report.round(2).to_string())
print("\nLarge skewness may indicate an asymmetric distribution.")
