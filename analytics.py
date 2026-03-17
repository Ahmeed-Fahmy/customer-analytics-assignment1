import pandas as pd
import sys
import subprocess


df = pd.read_csv(sys.argv[1], low_memory=False)

insight1 = f"Player count per PC1 bin:\n{df['PC1_bin'].value_counts()}"
open("insight1.txt", "w").write(insight1)
print("Insight 1 saved") 

insight2 = f"PC1 mean by PC1_bin:\n{df.groupby('PC1_bin')['PC1'].mean()}"
open("insight2.txt", "w").write(insight2)
print("Insight 2 saved")

insight3 = f"Statistical summary:\n{df.describe().to_string()}"
open("insight3.txt", "w").write(insight3)
print("Insight 3 saved")

subprocess.run(["python", "visualize.py", sys.argv[1]])