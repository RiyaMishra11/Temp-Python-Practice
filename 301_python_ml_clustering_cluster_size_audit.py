# 301 - ML Clustering Cluster Size Audit
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
X,_=make_blobs(n_samples=180,centers=4,cluster_std=1.2,random_state=42)
X_scaled=StandardScaler().fit_transform(X)
labels=KMeans(n_clusters=4,random_state=42,n_init=10).fit_predict(X_scaled)
sizes=pd.Series(labels).value_counts().sort_index()
report=pd.DataFrame({"cluster":sizes.index,"sample_count":sizes.values,"percentage":(sizes.values/len(labels)*100).round(1)})
print(report.to_string(index=False))
print("Small clusters may need inspection; size alone does not prove poor quality.")
