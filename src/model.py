# SECTION HEADING: Modeling
import pandas as pd
import json
import logging
from typing import Tuple, Dict, Any
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix
from src.exceptions import ModelTrainingError
import numpy as np

def train_and_evaluate(df: pd.DataFrame, target_col: str = 'target') -> Tuple[Dict[str, Any], Any, Any]:
    """Trains models and evaluates performance."""
    try:
        if target_col not in df.columns:
            raise ValueError(f"Target column {target_col} not found in dataframe.")
            
        X = df.drop(columns=[target_col])
        y = df[target_col]
        
        # Use only numeric columns
        X = X.select_dtypes(include=['number'])
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        metrics = {}
        
        # Random Forest
        rf = RandomForestClassifier(n_estimators=100, random_state=42)
        rf.fit(X_train, y_train)
        rf_preds = rf.predict(X_test)
        rf_probs = rf.predict_proba(X_test)[:, 1] if len(np.unique(y)) > 1 else np.zeros(len(y_test))
        
        rf_conf_matrix = confusion_matrix(y_test, rf_preds).tolist()
        
        metrics['RandomForest'] = {
            'accuracy': float(accuracy_score(y_test, rf_preds)),
            'precision': float(precision_score(y_test, rf_preds, zero_division=0)),
            'recall': float(recall_score(y_test, rf_preds, zero_division=0)),
            'f1': float(f1_score(y_test, rf_preds, zero_division=0)),
            'confusion_matrix': rf_conf_matrix
        }
        
        try:
            metrics['RandomForest']['roc_auc'] = float(roc_auc_score(y_test, rf_probs))
        except ValueError:
            metrics['RandomForest']['roc_auc'] = 0.0
                
        # Logistic Regression
        lr = LogisticRegression(max_iter=1000, random_state=42)
        lr.fit(X_train, y_train)
        lr_preds = lr.predict(X_test)
        lr_probs = lr.predict_proba(X_test)[:, 1] if len(np.unique(y)) > 1 else np.zeros(len(y_test))
        
        lr_conf_matrix = confusion_matrix(y_test, lr_preds).tolist()
        
        metrics['LogisticRegression'] = {
            'accuracy': float(accuracy_score(y_test, lr_preds)),
            'precision': float(precision_score(y_test, lr_preds, zero_division=0)),
            'recall': float(recall_score(y_test, lr_preds, zero_division=0)),
            'f1': float(f1_score(y_test, lr_preds, zero_division=0)),
            'confusion_matrix': lr_conf_matrix
        }
        
        try:
            metrics['LogisticRegression']['roc_auc'] = float(roc_auc_score(y_test, lr_probs))
        except ValueError:
            metrics['LogisticRegression']['roc_auc'] = 0.0
        
        with open('results/model_metrics.json', 'w') as f:
            json.dump(metrics, f, indent=4)
            
        logging.info("Model evaluation completed.")
        return metrics, rf, (X_test, y_test, rf_probs, lr_probs)
    except Exception as e:
        raise ModelTrainingError(f"Error during model training: {e}")
