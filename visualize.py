import sys
import pandas as pd
import matplotlib.pyplot as plt
import subprocess

df= pd.read_csv(sys.argv[1], low_memory=False)
# Histogram
plt.figure(figsize=(10, 6))
df['PC1'].hist(bins=30)
plt.title('Distribution of PC1')
plt.xlabel('PC1 Value')
plt.ylabel('Frequency')

#bar chart of PC1_bin counts
plt.figure(figsize=(10, 6))
df['PC1_bin'].value_counts().plot(kind='bar')
plt.title('Count of PC1_bin Categories')
plt.xlabel('PC1_bin Category')
plt.ylabel('Count')

#scatter plot of PC1 vs PC2
plt.figure(figsize=(10, 6))
plt.scatter(df['PC1'], df['PC2'], alpha=0.5)
plt.title('PC1 vs PC2')
plt.xlabel('PC1')
plt.ylabel('PC2')

plt.tight_layout()
plt.savefig("summary_plot.png")
print("Visualization saved as summary_plot.png")

subprocess.run(["python", "cluster.py", sys.argv[1]])