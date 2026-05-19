# SECTION HEADING: Feature Engineering
import pandas as pd
from typing import List
from collections import namedtuple
from src.exceptions import DataProcessingError
import logging

PatientRecord = namedtuple('PatientRecord', ['age', 'cholesterol', 'target'])

def create_features(df: pd.DataFrame) -> pd.DataFrame:
    """Creates new features using comprehensions and generators."""
    try:
        df_new = df.copy()
        
        # Advanced Python Collections: namedtuple usage demonstration
        if 'age' in df_new.columns and 'chol' in df_new.columns and 'target' in df_new.columns:
            sample_records = [PatientRecord(row.age, row.chol, row.target) for index, row in df_new.head().iterrows()]
            logging.info(f"Sample namedtuples: {sample_records[:2]}")
        
        # List comprehension
        if 'age' in df_new.columns:
            # Assume age was normalized, this is just illustrative, we should ideally check range
            # If normalized, age is between 0 and 1. We will skip categorical mapping if it's normalized.
            pass
            
        # Generator expression for computing something
        if 'age' in df_new.columns and 'chol' in df_new.columns:
            # Compute a synthetic risk score (generator expression)
            risk_generator = ((row.age * row.chol) for index, row in df_new.iterrows())
            df_new['synthetic_risk_score'] = list(risk_generator)
            
        # Set comprehension: find unique categorical values (if any were left unencoded)
        if 'cp' in df_new.columns:
            unique_cp = {cp_val for cp_val in df_new['cp']}
            logging.info(f"Unique chest pain types using set comprehension: {unique_cp}")
                
        return df_new
    except Exception as e:
        raise DataProcessingError(f"Error engineering features: {e}")
