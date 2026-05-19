import pytest
import pandas as pd
import numpy as np
from src.data_cleaner import clean_data

def test_clean_data_handles_nulls():
    df = pd.DataFrame({'age': [50, np.nan, 40], 'sex': ['M', 'F', np.nan], 'target': [1, 0, 1]})
    cleaned_df = clean_data(df)
    
    assert cleaned_df.isnull().sum().sum() == 0
    # Numeric median imputation -> median is 45.0
    # Then Min-Max normalization -> (45.0 - 40) / (50 - 40) = 0.5
    assert cleaned_df['age'].iloc[1] == pytest.approx(0.5)
