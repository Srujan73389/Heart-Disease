# SECTION HEADING: Data Cleaning
import pandas as pd
from src.exceptions import DataProcessingError
import logging
from collections import defaultdict

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Cleans data: handles nulls, encodes categoricals, normalizes numerics."""
    try:
        df_clean = df.copy()
        
        # Using a defaultdict to track missing value counts
        missing_counts = defaultdict(int)
        for col in df_clean.columns:
            null_count = df_clean[col].isnull().sum()
            if null_count > 0:
                missing_counts[col] = null_count
                if not pd.api.types.is_numeric_dtype(df_clean[col]):
                    df_clean[col] = df_clean[col].fillna(df_clean[col].mode()[0])
                else:
                    df_clean[col] = df_clean[col].fillna(df_clean[col].median())
        
        logging.info(f"Missing values handled: {dict(missing_counts)}")
        
        # Normalization (Min-Max) for numeric columns, skipped for target
        numeric_cols = df_clean.select_dtypes(include=['number']).columns
        cols_to_normalize = [c for c in numeric_cols if c != 'target' and df_clean[c].nunique() > 2]
        
        for col in cols_to_normalize:
            min_val = df_clean[col].min()
            max_val = df_clean[col].max()
            if max_val > min_val:
                df_clean[col] = (df_clean[col] - min_val) / (max_val - min_val)
                
        return df_clean
    except Exception as e:
        raise DataProcessingError(f"Error cleaning data: {e}")
