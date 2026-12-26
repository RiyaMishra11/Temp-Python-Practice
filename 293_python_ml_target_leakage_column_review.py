# 293 - ML Target Leakage Column Review
import pandas as pd
df = pd.DataFrame({"customer_age":[22,35,41,29],
                   "monthly_visits":[2,5,3,7],
                   "purchase_amount":[0,1500,0,2200],
                   "purchase_status":[0,1,0,1]})
target = "purchase_status"
features = [c for c in df.columns if c != target]
terms = ["status","result","outcome","after","final","purchase"]
flagged = [c for c in features if any(t in c.lower() for t in terms)]
print("Target:", target)
print("Candidate features:", features)
print("Columns needing manual leakage review:", flagged or "None flagged")
print("\nThis name-based check is only a reminder, not proof of leakage.")
print("Remove features that are only known after the prediction event.")
