# CartDNA — Analysis Pipeline
## Step-by-Step Methodology

## Phase 1: Data Preparation (01_data_preparation.ipynb)
1. Load raw transaction + behaviour data
2. Fix DATE format (Excel serial → proper datetime)
3. Remove 1 duplicate transaction
4. Remove outliers (PROD_QTY > 20 — 2 rows removed)
5. Extract BRAND from PROD_NAME (first word + mapping)
6. Extract PACK_SIZE from PROD_NAME (regex — \d+g)
7. Merge both datasets on LYLTY_CARD_NBR (LEFT JOIN)
8. Export → data/processed/merged_transactions.csv
   (264,833 rows, 12 columns, 28.23 MB)

## Phase 2: EDA + Hypothesis Testing (02_eda_hypothesis_testing.ipynb)
1. Univariate Analysis
   → TOT_SALES distribution (mean AUD 7.30)
   → Top 10 brands by transactions + revenue
   → Pack size analysis (175g dominates)
2. Outlier Analysis (IQR Method)
   → TOT_SALES: 576 outliers above AUD 14.90
   → PROD_QTY: IQR method not suitable
3. Bivariate Analysis
   → Sales vs Lifestage
   → Sales vs Customer Tier (Premium/Mainstream/Budget)
4. Time Series Analysis
   → Monthly sales trend (Jul 2018 → Jun 2019)
   → Peak: December 2018 (AUD 167,913)
   → Low: February 2019 (AUD 150,665)
5. Store Performance
   → 272 total stores, 9 inactive removed
   → Top store: Store 226 (AUD 17,605)
6. Hypothesis Testing (A/B Style)
   → Test 1: Premium vs Mainstream
     p=0.0000, Cohen's D=0.054 (Negligible)
   → Test 2: Older Families vs Young Singles
     p=0.0000, Cohen's D=0.875 (Large) ✅
7. Export charts → images/

## Phase 3: Customer Clustering (03_customer_clustering.ipynb)
1. RFM Calculation
   → 72,636 customers
   → Reference date: 2019-07-01
2. StandardScaler applied (mean=0, std=1)
3. PCA Visualization (98.5% variance preserved)
4. Optimal K Selection
   → Elbow Method + Silhouette Score
   → Sample: 20,000 customers
   → Decision: K=4
5. K-Means Clustering (K=4, random_state=42)
6. Cluster Profiling + Naming
   → VIP/Champions  : 9,387  (AUD 64.27 avg)
   → Loyal Customers: 20,536 (AUD 38.64 avg)
   → At Risk        : 25,950 (AUD 14.10 avg)
   → Lost Customers : 16,763 (AUD 10.17 avg)
7. Export → data/processed/rfm_customer_segments.csv

## Phase 4: Tableau Export (04_tableau_data_export.ipynb)
1. KPI Summary calculated + exported
   → outputs/kpi_summary.csv
2. Cluster performance exported
   → outputs/cluster_performance.csv
3. Tableau ready data exported
   → outputs/tableau_ready.csv (38.69 MB)

## Phase 5: Tableau Dashboard
1. 16 sheets created
2. 3 Dashboards:
   → Executive Summary
   → Customer Analytics
   → Store Performance
3. Story — 6 story points
4. Published → Tableau Public

## Tech Stack
- Python    : Pandas, NumPy, Scikit-learn, 
              Matplotlib, Seaborn, SciPy
- SQL       : SQLite via groupby operations
- Tableau   : Interactive dashboards + Story
- Jupyter   : Analysis notebooks