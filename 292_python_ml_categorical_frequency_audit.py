# 292 - ML Categorical Frequency Audit
import pandas as pd
df = pd.DataFrame({"department":["Sales","IT","Sales","HR","IT","Sales","Finance","IT"],
                   "city":["Delhi","Pune","Delhi","Noida","Pune","Mumbai","Delhi","Pune"]})
for col in df.select_dtypes(include="object").columns:
    counts = df[col].value_counts(dropna=False)
    pct = df[col].value_counts(normalize=True, dropna=False) * 100
    report = pd.DataFrame({"count":counts, "percentage":pct.round(1)})
    print(f"\nFrequency report: {col}")
    print(report.to_string())
    print("Unique categories:", df[col].nunique(dropna=False))
