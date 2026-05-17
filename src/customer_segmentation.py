# ============================================
# CartDNA — Retail Customer Intelligence
# Module  : customer_segmentation.py
# Purpose : Reusable RFM calculation and
#           K-Means clustering functions
# ============================================

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


def calculate_rfm(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate RFM metrics for each customer.

    - Recency   : Days since last purchase
    - Frequency : Total number of transactions
    - Monetary  : Total amount spent (AUD)
    """
    reference_date = df['DATE'].max() + pd.Timedelta(days=1)
    print(f" Reference date : {reference_date}")

    rfm = df.groupby('LYLTY_CARD_NBR').agg(
        Recency   = ('DATE', lambda x: (reference_date - x.max()).days),
        Frequency = ('TXN_ID', 'count'),
        Monetary  = ('TOT_SALES', 'sum')
    ).reset_index()

    
    print(f"   RFM calculated : {rfm.shape[0]:,} customers")
    return rfm


def scale_rfm(rfm: pd.DataFrame) -> tuple:
    """
    Apply StandardScaler to RFM features.
    Returns scaled array and fitted scaler object.

    Scaling ensures equal feature importance in K-Means.
    """
    scaler = StandardScaler()
    rfm_scaled = scaler.fit_transform(
        rfm[['Recency', 'Frequency', 'Monetary']]
    )
    print(f"   Scaling complete : mean=0, std=1")
    return rfm_scaled, scaler


def apply_kmeans(
    rfm: pd.DataFrame,
    rfm_scaled: np.ndarray,
    n_clusters: int = 4,
    random_state: int = 42
) -> pd.DataFrame:
    """
    Apply K-Means clustering to scaled RFM data.
    Adds 'Cluster' column to rfm DataFrame.

    n_clusters : Number of clusters (default=4)
    random_state : For reproducibility (default=42)
    """
    kmeans = KMeans(
        n_clusters=n_clusters,
        random_state=random_state,
        n_init=10
    )
    rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)
    print(f"   K-Means complete : {n_clusters} clusters")
    print(f"   Distribution :\n{rfm['Cluster'].value_counts().sort_index()}")
    return rfm, kmeans


def assign_segment_names(
    rfm: pd.DataFrame,
    cluster_names: dict
) -> pd.DataFrame:
    """
    Map cluster numbers to meaningful business segment names.

    cluster_names : dict mapping cluster int to segment name
    Example:
        {3: 'VIP / Champions', 0: 'Loyal Customers', ...}
    """
    rfm['Segment'] = rfm['Cluster'].map(cluster_names)
    print(f"\n   Segments assigned:")
    print(rfm['Segment'].value_counts())
    return rfm