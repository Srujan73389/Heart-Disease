import pytest
import pandas as pd
import os
from src.model import train_and_evaluate
from src.exceptions import ModelTrainingError

def test_train_and_evaluate(tmp_path):
    # Setup results dir
    os.makedirs('results', exist_ok=True)
    
    df = pd.DataFrame({
        'age': [50, 60, 40, 30, 55]*10,
        'chol': [200, 250, 180, 150, 220]*10,
        'target': [1, 0, 1, 0, 1]*10
    })
    
    metrics, model, test_data = train_and_evaluate(df)
    
    assert 'RandomForest' in metrics
    assert 'LogisticRegression' in metrics
    assert metrics['RandomForest']['accuracy'] >= 0.0

def test_train_and_evaluate_no_target():
    df = pd.DataFrame({'age': [50, 60]})
    with pytest.raises(ModelTrainingError, match="Error during model training"):
        train_and_evaluate(df, target_col='target')
