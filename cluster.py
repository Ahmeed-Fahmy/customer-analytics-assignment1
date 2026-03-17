import sys
import pandas as pd
import numpy as np
import subprocess
from sklearn.cluster import KMeans

df= pd.read_csv(sys.argv[1], low_memory=False)
x=df[["PC1","PC2","PC3"]]
kmeans=KMeans(n_clusters=3, random_state=42)
df["Cluster"]=kmeans.fit_predict(x)

cluster_counts = df["Cluster"].value_counts()

with open("cluster_counts.txt", "w") as f:
    f.write("No. of players in each cluster:\n")
    for cluster, count in cluster_counts.items():
        f.write(f"Cluster {cluster}: {count} players\n")

print("Cluster counts saved to cluster_counts.txt")

