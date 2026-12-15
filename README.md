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

#### 5. DBSCAN Anomaly Analysis

Applied DBSCAN to identify shops with unusual density-based behavioral patterns.

The selected configuration identified 89 noise shops out of 17,491, approximately 0.51