# 300 - ML Time-Series Date Gap Audit
import pandas as pd
dates=pd.to_datetime(["2026-01-01","2026-01-02","2026-01-03","2026-01-05","2026-01-06","2026-01-09"])
series=pd.Series(dates).sort_values().reset_index(drop=True)
report=pd.DataFrame({"date":series,"gap_from_previous_days":series.diff().dt.days})
print(report.to_string(index=False))
print("\nIntervals larger than one day:")
print(report[report["gap_from_previous_days"]>1].to_string(index=False))
print("Consider weekends, holidays, and expected data frequency before flagging gaps.")
