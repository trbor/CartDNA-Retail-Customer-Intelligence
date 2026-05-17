# ============================================
# CartDNA — Retail Customer Intelligence
# Module  : data_cleaning.py
# Purpose : Reusable cleaning functions for
#           transaction and behaviour data
# ============================================

import pandas as pd
import numpy as np


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove exact duplicate rows from DataFrame.
    Return cleaned DataFrame.
    """

    before = df.shape[0]
    df = df.drop_duplicates()
    after = df.shape[0]
    print(f" Duplicated removed : {before - after}")
    return df


def fix_date_column(df: pd.DataFrame, col: str = 'DATE') -> pd.DataFrame:
    """
    Convert Excel serial integer to proper datetime.
    Excel counts days starting from 1899-12-30 as day 0.
    """
    df = df.copy()
    df[col] = df[col].apply(
        lambda x: pd.Timestamp('1899-12-30') + pd.Timedelta(days = int(x))
    )
    print(f" Date fixed. Sample: {df[col].head(2).tolist()}")
    return df


def remove_outliers(df: pd.DataFrame, col: str = 'PROD_QTY', max_val: int = 20) -> pd.DataFrame:
    """
    Remove rows where col values exceeds max_val.
    PROD_QTY > 20 is treated as data entry error in retail context.
    """
    before = df.shape[0]
    df = df[df[col] <= max_val]
    after = df.shape[0]
    print(f" Outliers removed : {before - after}")
    return df


def extract_pack_size(df: pd.DataFrame) -> pd.DataFrame:
    """
    Extract numeric pack size in grams from PROD_NAME.
    Example: 'Kettle Chips 175g' → 175.0
    """
    df = df.copy()
    df['PACK_SIZE'] = (
        df['PROD_NAME']
        .str.extract(r'(\d+)g', expand=False)
        .astype(float)
    )
    print(f"   PACK_SIZE extracted : {df['PACK_SIZE'].nunique()} unique sizes")
    return df


def extract_brand(df: pd.DataFrame) -> pd.DataFrame:
    """
    Extract brand name from PROD_NAME.
    Step 1 - Take first word as brand.
    Step 2 - Apply manual corrections for knows multi-word brands.
    """
    df = df.copy()

    # First word of PROD_NAME = brand
    df['BRAND'] = (
        df['PROD_NAME']
        .str.strip()
        .str.split()
        .str[0]
        .str.upper()
    )

    #Manual corrections for incorrectly split brand names
    brand_mapping = {
        'NATURAL' : 'NATURAL CHIP CO',
        'RED' : 'RED ROCK DELI',
        'GRAIN' : 'GRAIN WAVES',
        'SNBTS' : 'SUNBITES',
    }
    df['BRAND'] = df['BRAND'].replace(brand_mapping)
    print(f" BRAND extracted : {df['BRAND'].nunique()} unique brands")
    return df


def merge_datasets(
    df_transactions: pd.DataFrame,
    df_behaviour: pd.DataFrame
) -> pd.DataFrame:
    """
    Merge transaction and behaviour data on LYLTY_CARD_NBR.
    LEFT JOIN - retain all transactions.
    """
    df_merged = df_transactions.merge(
        df_behaviour,
        on = 'LYLTY_CARD_NBR',
        how = 'left'
    )
    unmatched = df_merged['LIFESTAGE'].isnull().sum()
    if unmatched > 0:
        print(f" Unmatched transactions: {unmatched}")
    else:
        print(f" Unmatched transactions: 0")
    return df_merged





    