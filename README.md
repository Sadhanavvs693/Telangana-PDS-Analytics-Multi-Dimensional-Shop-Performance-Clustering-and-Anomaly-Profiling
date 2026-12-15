# Telangana Public Distribution System (PDS) Analytics

## Multi-Dimensional FPS Shop Performance Clustering and Anomaly Profiling

### Project Overview

This project analyzes Telangana's Public Distribution System (PDS) using transaction, ration card and Fair Price Shop (FPS) location datasets.

The objective is to understand FPS shop performance, transaction behavior, portability patterns and unusual shop-level activity using Exploratory Data Analysis (EDA), feature engineering, machine learning clustering and geospatial visualization.

An interactive Streamlit dashboard presents the analytical findings through six sections.

### Project Objectives

- Analyze district-wise FPS shop and transaction performance.
- Study portability and commodity distribution patterns.
- Engineer meaningful shop-level performance features.
- Identify behavioral groups using K-Means clustering.
- Explore unusual shop behavior using DBSCAN.
- Visualize FPS shop locations across Telangana.
- Compare individual shop performance against cluster averages.

### Dataset Description

The project uses three primary datasets:

1. **Card Status Data** – ration card and entitlement information.
2. **Transaction Data** – monthly FPS transaction information.
3. **FPS Location Data** – shop identifiers, districts, addresses and geographical coordinates.

The consolidated transaction dataset contains 482,407 monthly records, representing 17,491 unique FPS shops across 33 districts.

The observed transaction period covers January 2023 to May 2025, with 28 available months. October 2024 is absent, and 2025 contains partial-year observations.

### Methodology

#### 1. Data Acquisition and Consolidation

- Combined multiple CSV files.
- Inspected data types, missing values and duplicate records.
- Standardized join keys.
- Merged transaction, card status and FPS location information.

#### 2. Exploratory Data Analysis

- District-wise transaction analysis.
- Commodity distribution analysis.
- Portability analysis.
- Shop-level performance comparisons.
- Time coverage and activity analysis.

#### 3. Feature Engineering

Created shop-level features including:

- Total Transactions
- Average Monthly Transactions
- Average Portability
- Average Utilization
- Months Active
- Transaction Coefficient of Variation (CV)

#### 4. K-Means Clustering

Applied StandardScaler to the three primary clustering features:

- Average Monthly Transactions
- Average Portability
- Average Utilization

Evaluated different cluster counts using silhouette scores and selected five behavioral groups for detailed profiling and interpretability.

The five behavioral personas are:

| Cluster | Behavioral Persona |
|---|---|
| 0 | Stable Moderate-Activity |
| 1 | High-Activity High-Portability |
| 2 | Low-Activity Low-Portability |
| 3 | High-Demand High-Portability |
| 4 | Moderate-Activity High-Portability |

**Cluster profiles**

| Cluster | Shop Count | Avg. Monthly Transactions | Avg. Portability | Avg. Utilization |
|---|---:|---:|---:|---:|
| 0 | 6,704 | 439.08 | 0.1402 | 87.44% |
| 1 | 3,088 | 565.76 | 0.6212 | 94.73% |
| 2 | 5,150 | 271.91 | 0.0884 | 71.61% |
| 3 | 1,037 | 1,154.69 | 0.7207 | 119.91% |
| 4 | 1,512 | 313.43 | 0.5909 | 60.31% |

K-Means with five clusters was retained for behavioral interpretability. The highest silhouette score among the evaluated configurations was obtained with two clusters (0.4714), while the five-cluster solution achieved 0.2821.

#### 5. DBSCAN Anomaly Analysis

Applied DBSCAN to identify shops with unusual density-based behavioral patterns.

Configuration:
- Epsilon (`eps`): 0.5
- Minimum samples (`min_samples`): 5

The selected configuration identified 89 noise shops out of 17,491, approximately 0.51%.

These shops represent observations that do not fit the density-based cluster structure under the selected parameters. They are not automatically evidence of fraud or misconduct.

#### 6. Principal Component Analysis (PCA)

Applied PCA to visualize the clustering structure in a reduced-dimensional space.

- Dataset shape: 17,491 shops with three clustering features.
- Two principal components were retained for visualization.
- PC1 explained approximately 62.83% of the variance.
- PC2 explained approximately 22.88% of the variance.
- Combined explained variance: **85.71%**.

### Key Analytical Findings

- The analysis covers 33 districts and 17,491 unique FPS shops.
- Hyderabad recorded the highest total transaction volume among districts in the analyzed period.
- Hyderabad also recorded the highest portability transaction volume and portability rate, approximately 77.77%.
- Rice FSC recorded the highest commodity transaction quantity among the analyzed commodity columns.
- The K-Means analysis identified five distinct shop-performance personas.
- The High-Demand High-Portability cluster recorded the highest average monthly transactions and average utilization.
- DBSCAN identified a small group of density-based noise observations for further examination.
- The geospatial dataset contains 17,164 shops with usable coordinates.

### Streamlit Dashboard

The project includes an interactive dashboard with six sections:

1. **Main Dashboard**
   - Key performance indicators.
   - District and year filters.
   - Overall shop and transaction summaries.
   - Cluster distribution.

2. **District Analysis**
   - District-wise shop performance.
   - Transaction comparisons.
   - Commodity distribution.
   - District-level analytical insights.

3. **Cluster Analysis**
   - K-Means cluster distribution.
   - Behavioral persona profiles.
   - Cluster comparisons.
   - District-wise cluster distribution.

4. **Geospatial Analysis**
   - FPS shop location visualization.
   - Geographic distribution of shops.
   - K-Means cluster-based map visualization.
   - Shops without usable coordinates.

5. **Shop Performance**
   - Individual FPS shop selection.
   - Shop-level performance metrics.
   - Cluster persona identification.
   - Comparison with cluster averages.

6. **Anomaly Analysis**
   - DBSCAN noise distribution.
   - Transaction volatility analysis.
   - Portability and volatility comparisons.
   - Identification of unusual shop-level observations.

### Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| Dimensionality Reduction | PCA |
| Clustering | K-Means, DBSCAN |
| Geospatial Visualization | PyDeck, Folium |
| Dashboard | Streamlit |
| Development Environment | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

### Project Structure

```text
Telangana-PDS-Analytics/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── notebooks/
│   ├── 01_dataset_inspection.ipynb
│   ├── 02_data_preprocessing.ipynb
│   └── 03_exploratory_data_analysis.ipynb
│
├── src/
│   └── 01_data_inventory.py
│
├── pages/
│   ├── 1_District_Analysis.py
│   ├── 2_Cluster_Analysis.py
│   ├── 3_Geospatial_Analysis.py
│   ├── 4_Shop_Performance.py
│   └── 5_Anomaly_Analysis.py
│
└── outputs/
    ├── district_cluster_heatmap.png
    ├── district_cluster_percentage.csv
    ├── district_dominant_clusters.csv
    ├── final_cluster_profile.csv
    ├── final_pds_shop_clusters.csv
    └── final_pds_shop_clusters_geo.csv
```

**Note:** Raw and processed datasets are maintained locally and excluded from GitHub because of their size. The dashboard requires the corresponding datasets in the expected local folders.

### Installation and Execution

#### 1. Clone the repository

```bash
git clone https://github.com/Sadhanavvs693/Telangana-PDS-Analytics-Multi-Dimensional-Shop-Performance-Clustering-and-Anomaly-Profiling.git
```

#### 2. Navigate to the project directory

```bash
cd Telangana-PDS-Analytics-Multi-Dimensional-Shop-Performance-Clustering-and-Anomaly-Profiling
```

#### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

#### 4. Install dependencies

```bash
pip install -r requirements.txt
```

#### 5. Add the required datasets

Place the required processed master dataset at:

```text
data_processed/telangana_pds_master.csv
```

The dashboard also requires the clustering result files inside the `outputs/` directory. These output files are included in the repository.

The raw datasets are not included in the GitHub repository.

#### 6. Run the Streamlit application

```bash
streamlit run app.py
```

### Limitations

- October 2024 transaction observations are unavailable.
- The 2025 dataset covers only part of the year.
- Some FPS shops do not have usable geographical coordinates.
- Utilization is calculated as a transaction-to-total-ration-card ratio and should not be interpreted as a direct measure of beneficiary coverage.
- DBSCAN noise observations require further investigation and do not establish fraud or irregularities.
- Clustering results depend on the selected features, scaling method and algorithm parameters.

### Future Enhancements

- Incorporate additional years of PDS transaction data.
- Improve geographical coverage by obtaining missing FPS coordinates.
- Explore alternative clustering algorithms and parameter optimization.
- Develop more detailed temporal and seasonal performance analysis.
- Add automated monitoring of unusual transaction patterns.
- Deploy the dashboard for wider accessibility.

### Conclusion

This project provides a multi-dimensional analytical view of Telangana's Public Distribution System by combining data analysis, feature engineering, machine learning clustering and geospatial visualization.

The five K-Means behavioral groups help characterize FPS shop performance, while DBSCAN provides an additional method for identifying unusual density-based patterns.

The interactive Streamlit dashboard brings these findings together, supporting district-level monitoring, shop-level comparisons and further investigation of PDS transaction behavior.

---

**Developed as a Data Analytics and Machine Learning project using Telangana Public Distribution System data.**