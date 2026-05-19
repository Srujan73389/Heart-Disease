# Heart Disease Prediction Data Science Pipeline (CSE4111A)

## Overview
This project is an end-to-end Python data science pipeline for predicting the presence of heart disease based on the Heart Disease UCI dataset. It demonstrates advanced Python concepts, custom exception handling, filesystem operations, data preprocessing, machine learning model training, and data visualization. The project also includes a concurrency analysis to evaluate the effects of the Global Interpreter Lock (GIL) and a Test-Driven Development (TDD) setup.

## Dataset
The dataset used is the Heart Disease UCI dataset, containing clinical attributes such as age, cholesterol, and blood pressure to predict heart disease presence.

## Project Structure
```text
heart_disease_dsf/
├── data/                  # Raw and processed data
├── src/                   # Source code modules
├── concurrency/           # Concurrency and GIL analysis script
├── tests/                 # Unit tests and debugging session
├── results/               # Saved model metrics and benchmark results
├── plots/                 # Data and model visualizations
├── logs/                  # Application logs
├── main.py                # Main execution script
├── requirements.txt       # Project dependencies
├── setup.py               # Package setup
├── Makefile               # Utility commands
└── README.md              # Project documentation
```

## Setup Instructions
1. Ensure Python 3.10+ is installed.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Linux/Mac:
   source venv/bin/activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment (optional):
   Copy `.env.example` to `.env`.

## How to Run
- **Complete Pipeline (Sections 1 & 2):**
  ```bash
  python main.py
  ```
  *(This will generate dummy data if the real dataset is not found in `data/raw/heart_disease.csv`)*

- **Run Tests (Section 3):**
  ```bash
  make test
  # Or use pytest directly: pytest tests/
  ```

- **Run Test Coverage:**
  ```bash
  make coverage
  ```

- **Run Debugging Session:**
  ```bash
  python tests/debug_session.py
  ```

## References
[1] "Heart Disease UCI", Kaggle, [Online]. Available: https://www.kaggle.com/datasets/redwankarimsony/heart-disease-uci.
