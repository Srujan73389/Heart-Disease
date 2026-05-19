import pytest
import pandas as pd
from src.feature_engineering import create_features

def test_create_features():
    df = pd.DataFrame({'age': [50, 60], 'chol': [200, 250], 'target': [1, 0]})
    new_df = create_features(df)
    
    assert 'synthetic_risk_score' in new_df.columns
    assert list(new_df['synthetic_risk_score']) == [10000, 15000]
