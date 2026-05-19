# CSE4111A Data Science Foundation - Assignment Report Draft

**Course Code**: CSE4111A
**Course Title**: Data Science Foundation
**Student Name**: [Your Name]
**Registration No**: [Your Reg No]
**Date**: 25th May 2026

---

## 1. Problem Statement
Heart disease remains one of the leading causes of mortality globally. Early detection and prevention are critical for improving patient outcomes. This project aims to predict the presence or absence of heart disease in a patient based on clinical attributes such as age, cholesterol, and blood pressure using advanced Python data science techniques. The dataset used is the "Heart Disease UCI" dataset, which contains 303 instances and 14 clinical attributes.

## 2. Section 1 Analysis

### Dataset Description and EDA Findings
The Heart Disease dataset features a mix of categorical and numerical variables. Exploratory Data Analysis (EDA) revealed typical distributions of age and cholesterol, with varying correlations to the target variable. Null values were processed via mode (for categoricals) and median (for numerics) imputation.

### Design Choices for Collections, Comprehensions, Generators
- **Collections:** The `defaultdict` from the `collections` module was used in data cleaning to track missing value counts efficiently. `namedtuple` was used to cleanly define a `PatientRecord` for structured data access.
- **Comprehensions:** List and set comprehensions were utilized in feature engineering to categorize attributes quickly.
- **Generators:** A generator expression was used to compute a synthetic risk score on-the-fly (`(row.age * row.chol) / 100.0`), saving memory by avoiding intermediate lists.

### Exception Handling Strategy
Custom exceptions (`DataProcessingError`, `ModelTrainingError`, `FileOperationError`) were created and employed. Each major functional block is wrapped in a `try/except` block that intercepts standard Python exceptions and re-raises them as domain-specific exceptions.

### Filesystem Operations Design
The `os`, `pathlib`, and `shutil` modules were used to dynamically create structured directories (`data/raw`, `results`, `plots`, `logs`) and securely clean them as needed, ensuring all outputs are placed in a predictable structure.

### ML Model Selection Justification
Two models were trained: Logistic Regression (as a linear baseline) and Random Forest (an ensemble tree method). Random Forest generally handles non-linear relationships and interactions between clinical features better than Logistic Regression, and this was confirmed by the model metrics (Accuracy, F1-Score, ROC-AUC) saved to `results/model_metrics.json`.

### Efficiency Analysis
Comparing list comprehensions with generator expressions: The generator expression for creating risk scores operates with O(1) space complexity by yielding one value at a time, whereas list comprehensions require O(N) space, which is significant for larger healthcare datasets. Time complexity remains O(N) for both.

## 3. Section 2 Analysis

### Explanation of GIL
The Global Interpreter Lock (GIL) is a mutex in CPython that ensures only one thread executes Python bytecodes at a time. This simplifies memory management (as CPython is not inherently thread-safe) but prevents true parallelism for CPU-bound tasks.

### Benchmark Results
The results (saved in `results/concurrency_benchmark.json`) demonstrate:
- **Sequential:** Baseline time for CPU-bound heavy math.
- **Threading:** Slightly slower than sequential due to the overhead of context switching and the GIL.
- **Multiprocessing:** Significant speedup (near linear with core count) because each process has its own Python interpreter and memory space, bypassing the GIL.

### Recommendations
For production Python data science pipelines, CPU-bound tasks like model training or large dataframe operations should utilize `multiprocessing` or distributed computing frameworks. I/O-bound tasks, like downloading raw data from the UCI repository, can effectively use `threading` or `asyncio`.

## 4. Section 3 Analysis

### TDD Approach
Tests were implemented using `pytest` for all functional areas: data loading, cleaning, feature engineering, modeling, and file operations. Mock data structures were used to validate the logic without depending on the exact dataset files, ensuring robust assertions (e.g., asserting no nulls after cleaning). 

### pdb Debugging Walkthrough
In `tests/debug_session.py`, a bug was intentionally introduced where a mathematical operation `sum()` received a string instead of a numerical list. Using `pdb`:
- `n` (next) stepped through the code.
- `p data` revealed the incorrect type (string).
- The code was then updated to pass a proper Python list, fixing the bug.

### Deployment Readiness
The project contains `requirements.txt` with pinned versions, a `setup.py` for packaging, and a `Makefile` to streamline testing and installation processes. 

## 5. Conclusion
This assignment successfully demonstrated a comprehensive Python data science pipeline. By applying advanced data structures, concurrency handling, and rigorous software engineering principles (TDD, exception handling), a robust structure was established for healthcare predictive modeling. These techniques fulfill the course objectives regarding scalable data science application development.

## 6. References
[1] R. K. Sony, "Heart Disease UCI", Kaggle, 2026. [Online]. Available: https://www.kaggle.com/datasets/redwankarimsony/heart-disease-uci.
[2] Python Software Foundation, "threading — Thread-based parallelism", Python 3 Documentation, 2026.
[3] Python Software Foundation, "multiprocessing — Process-based parallelism", Python 3 Documentation, 2026.
[4] Scikit-learn developers, "RandomForestClassifier", Scikit-learn Documentation, 2026.
[5] Bokeh contributors, "Bokeh Interactive Visualizations", Bokeh Documentation, 2026.
