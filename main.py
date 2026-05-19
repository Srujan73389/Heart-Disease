import logging
from src.filesystem_ops import setup_directories
from src.data_loader import load_data
from src.data_cleaner import clean_data
from src.feature_engineering import create_features
from src.model import train_and_evaluate
from src.visualizations import plot_all
from concurrency.concurrency_analysis import run_benchmarks
import os
import pandas as pd
import numpy as np

# Configure logging
os.makedirs('logs', exist_ok=True)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', filename='logs/pipeline.log')
# Also print to console
console = logging.StreamHandler()
console.setLevel(logging.INFO)
logging.getLogger().addHandler(console)

def create_dummy_data_if_missing(file_path: str):
    if not os.path.exists(file_path):
        logging.info("Creating dummy dataset for demonstration since actual CSV is missing.")
        np.random.seed(42)
        n_samples = 300
        df = pd.DataFrame({
            'age': np.random.randint(30, 80, n_samples),
            'sex': np.random.randint(0, 2, n_samples),
            'cp': np.random.randint(0, 4, n_samples),
            'trestbps': np.random.randint(90, 200, n_samples),
            'chol': np.random.randint(120, 350, n_samples),
            'fbs': np.random.randint(0, 2, n_samples),
            'restecg': np.random.randint(0, 3, n_samples),
            'thalach': np.random.randint(70, 200, n_samples),
            'exang': np.random.randint(0, 2, n_samples),
            'oldpeak': np.random.uniform(0, 6.2, n_samples),
            'slope': np.random.randint(0, 3, n_samples),
            'ca': np.random.randint(0, 5, n_samples),
            'thal': np.random.randint(0, 4, n_samples),
            'target': np.random.randint(0, 2, n_samples)
        })
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        df.to_csv(file_path, index=False)

def main():
    print("--- Starting Pipeline ---")
    
    # 1. Setup Filesystem
    setup_directories()
    
    raw_data_path = "data/raw/heart_disease.csv"
    create_dummy_data_if_missing(raw_data_path)
    
    # 2. Data Processing
    print("Loading data...")
    df = load_data(raw_data_path)
    
    print("Cleaning data...")
    df_clean = clean_data(df)
    df_clean.to_csv("data/processed/heart_disease_cleaned.csv", index=False)
    
    print("Engineering features...")
    df_features = create_features(df_clean)
    
    # 3. Model Training
    print("Training models...")
    model_artifacts = train_and_evaluate(df_features, target_col='target')
    
    # 4. Visualizations
    print("Generating visualizations...")
    plot_all(df_features, model_artifacts)
    
    # 5. Concurrency Benchmark
    print("Running concurrency benchmarks...")
    run_benchmarks()
    
    print("--- Pipeline Completed Successfully ---")
    print("Check plots/, results/, and logs/ directories for outputs.")

if __name__ == "__main__":
    main()
