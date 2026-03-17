# Customer Analytics Pipeline — FIFA 22 Players Dataset

## Team Members
- Ahmed Fahmy - 231000587

## Dataset
- **Name:** FIFA 22 Complete Player Dataset
- **Source:** https://www.kaggle.com/datasets/stefanoleone992/fifa-22-complete-player-dataset
- **File used:** players_22.csv
- **Description:** Raw dataset containing ~19,000 FIFA 22 players with attributes like age, nationality, club, overall rating, and 70+ skill stats.

---

## Project Structure
```
customer-analytics/
├── Dockerfile
├── ingest.py
├── preprocess.py
├── analytics.py
├── visualize.py
├── cluster.py
├── summary.sh
├── README.md
└── results/
    ├── data_raw.csv
    ├── data_preprocessed.csv
    ├── insight1.txt
    ├── insight2.txt
    ├── insight3.txt
    ├── summary_plot.png
    └── cluster_counts.txt
```

---

## Execution Flow
```
players_22.csv
      ↓
ingest.py        → saves data_raw.csv
      ↓
preprocess.py    → cleans, encodes, scales, applies PCA, discretizes → saves data_preprocessed.csv
      ↓
analytics.py     → generates insight1.txt, insight2.txt, insight3.txt
      ↓
visualize.py     → generates summary_plot.png
      ↓
cluster.py       → applies K-Means clustering → saves cluster_counts.txt
      ↓
summary.sh       → copies all outputs to results/, stops container
```

---

## Docker Commands

### Build the image
```bash
sudo docker build -t customer-analytics .
```

### Run the container with volume mount
```bash
sudo docker run -it -v $(pwd):/app/pipeline customer-analytics
```

### Run the full pipeline inside the container
```bash
python ingest.py players_22.csv
```

### Copy results and stop the container
```bash
bash summary.sh
```

---

## Pipeline Steps

### 1. ingest.py
- Accepts dataset path as command-line argument
- Loads `players_22.csv` and saves a copy as `data_raw.csv`

### 2. preprocess.py
- **Data Cleaning:** removes duplicates, drops columns with 50%+ missing values, fills numeric nulls with median, fills categorical nulls with mode
- **Feature Transformation:** encodes low-cardinality categorical columns, drops high-cardinality ones, scales all numeric columns with StandardScaler
- **Dimensionality Reduction:** applies PCA to reduce to 10 principal components
- **Discretization:** bins PC1 into 4 labeled groups (Low, Medium, High, Very High)

### 3. analytics.py
- **Insight 1:** Player count per PC1 bin
- **Insight 2:** Mean PC1 value grouped by PC1 bin
- **Insight 3:** Full statistical summary of all principal components

### 4. visualize.py
- **Plot 1:** Histogram of PC1 distribution
- **Plot 2:** Bar chart of player count per PC1 bin
- **Plot 3:** Scatter plot of PC1 vs PC2

### 5. cluster.py
- Applies K-Means clustering (k=4) on PC1, PC2, PC3
- Saves number of players per cluster to `cluster_counts.txt`

### 6. summary.sh
- Copies all generated outputs into `results/`
- Stops and removes the running container

---

## Sample Output

### cluster_counts.txt
```
Number of players per cluster:
Cluster 0: 4821 players
Cluster 1: 5210 players
Cluster 2: 4987 players
Cluster 3: 4301 players
```

### insight1.txt
```
Player distribution across PC1 bins:
Low          XXXX
Medium       XXXX
High         XXXX
Very High    XXXX
```