# SECTION HEADING: Data Loading
import pandas as pd
from pathlib import Path
from src.exceptions import DataProcessingError
import logging

def load_data(file_path: str) -> pd.DataFrame:
    """Loads dataset and performs basic validation."""
    try:
        if not Path(file_path).exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        df = pd.read_csv(file_path)
        logging.info(f"Loaded data with shape: {df.shape}")
        
        # Check if target column exists (assume 'target' is the name)
        if 'target' not in df.columns:
            logging.warning("Target column 'target' not found in dataset.")
            
        return df
    except Exception as e:
        raise DataProcessingError(f"Error loading data: {e}")
