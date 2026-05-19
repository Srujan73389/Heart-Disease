import pytest
import pandas as pd
from unittest.mock import patch
from src.data_loader import load_data
from src.exceptions import DataProcessingError

def test_load_data_success(tmp_path):
    df = pd.DataFrame({'age': [50], 'target': [1]})
    file_path = tmp_path / "test.csv"
    df.to_csv(file_path, index=False)
    
    loaded_df = load_data(str(file_path))
    assert not loaded_df.empty
    assert list(loaded_df.columns) == ['age', 'target']

def test_load_data_file_not_found():
    with pytest.raises(DataProcessingError, match="Error loading data"):
        load_data("non_existent_file.csv")
