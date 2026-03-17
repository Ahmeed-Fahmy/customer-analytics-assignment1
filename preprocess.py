import sys
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import subprocess

file_path = sys.argv[1]
df = pd.read_csv(file_path, low_memory=False)

# Data Cleaning: handle missing values, remove duplicates
df.drop_duplicates(inplace=True)
df.dropna(thresh=len(df) * 0.5, axis=1, inplace=True)  #Threshold: drop columns with >50% missing
num_cols = df.select_dtypes(include=[np.number]).columns 
cat_cols = df.select_dtypes(include=['object']).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].median())
for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Feature Transformation: encode categorical columns, scale numeric ones
categorical_cols = df.select_dtypes(include=['object']).columns
for col in categorical_cols:
    if df[col].nunique() <= 5: 
        df[col] = pd.Categorical(df[col]).codes
    else:
        df.drop(columns=[col], inplace=True)
num_cols=df.select_dtypes(include=[np.number]).columns
scaler = StandardScaler()
df[num_cols] = scaler.fit_transform(df[num_cols])
# Dimensionality Reduction: apply PCA
pca = PCA(n_components=10)
df_pca = pca.fit_transform(df)
df_pca = pd.DataFrame(df_pca, columns=[f'PC{i+1}' for i in range(10)])

# Discretization: bin PC1 into 4 groups
df_pca["PC1_bin"] = pd.cut(df_pca["PC1"], bins=4, labels=["Low", "Medium", "High", "Very High"])

df_pca.to_csv("data_preprocessed.csv", index=False)
print("Data preprocessed successfully")

subprocess.run(["python", "analytics.py", "data_preprocessed.csv"])