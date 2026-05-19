# SECTION HEADING: Visualizations
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Any
import logging
from bokeh.plotting import figure, output_file, save
from bokeh.models import HoverTool
from src.exceptions import DataProcessingError
from sklearn.metrics import roc_curve, auc

def plot_all(df: pd.DataFrame, model_artifacts: Any) -> None:
    """Generates all required visualizations for the assignment."""
    try:
        metrics, rf_model, test_data = model_artifacts
        X_test, y_test, rf_probs, lr_probs = test_data
        
        # 1. Feature Distributions
        plt.figure(figsize=(10, 6))
        numeric_cols = df.select_dtypes(include=['number']).columns[:4] # plot up to 4
        for i, col in enumerate(numeric_cols, 1):
            plt.subplot(2, 2, i)
            sns.histplot(df[col], kde=True)
            plt.title(f'Distribution of {col}')
        plt.tight_layout()
        plt.savefig('plots/feature_distributions.png')
        plt.close()
        
        # 2. Correlation Heatmap
        plt.figure(figsize=(12, 10))
        corr = df.select_dtypes(include=['number']).corr()
        sns.heatmap(corr, annot=False, cmap='coolwarm')
        plt.title('Correlation Heatmap')
        plt.savefig('plots/correlation_heatmap.png')
        plt.close()
        
        # 3. ROC Curve
        plt.figure()
        fpr, tpr, _ = roc_curve(y_test, rf_probs)
        roc_auc = auc(fpr, tpr)
        plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'RF ROC curve (area = {roc_auc:.2f})')
        plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
        plt.xlabel('False Positive Rate')
        plt.ylabel('True Positive Rate')
        plt.title('Receiver Operating Characteristic')
        plt.legend(loc="lower right")
        plt.savefig('plots/roc_curve.png')
        plt.close()
        
        # 4. Confusion Matrix Heatmap
        plt.figure()
        cm = metrics['RandomForest']['confusion_matrix']
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
        plt.title('RF Confusion Matrix')
        plt.ylabel('True label')
        plt.xlabel('Predicted label')
        plt.savefig('plots/confusion_matrix.png')
        plt.close()
        
        # 5. Feature Importance
        plt.figure()
        importances = rf_model.feature_importances_
        indices = np.argsort(importances)[::-1]
        features = X_test.columns
        plt.bar(range(X_test.shape[1]), importances[indices], align='center')
        plt.xticks(range(X_test.shape[1]), [features[i] for i in indices], rotation=90)
        plt.title('Feature Importances (Random Forest)')
        plt.tight_layout()
        plt.savefig('plots/feature_importance.png')
        plt.close()
        
        # 6. 3D Scatter
        if len(numeric_cols) >= 3:
            fig = plt.figure(figsize=(10, 8))
            ax = fig.add_subplot(111, projection='3d')
            c_col = 'target' if 'target' in df.columns else numeric_cols[0]
            scatter = ax.scatter(df[numeric_cols[0]], df[numeric_cols[1]], df[numeric_cols[2]], c=df[c_col], cmap='viridis')
            ax.set_xlabel(numeric_cols[0])
            ax.set_ylabel(numeric_cols[1])
            ax.set_zlabel(numeric_cols[2])
            plt.title('3D Scatter Plot')
            fig.colorbar(scatter, label=c_col)
            plt.savefig('plots/3d_scatter.png')
            plt.close()
            
        # 7. Interactive Bokeh
        output_file("plots/interactive_bokeh.html")
        if len(numeric_cols) >= 2:
            p = figure(title="Interactive Scatter", x_axis_label=numeric_cols[0], y_axis_label=numeric_cols[1])
            source = dict(x=df[numeric_cols[0]], y=df[numeric_cols[1]], desc=df.index.astype(str))
            scatter_plot = p.scatter('x', 'y', source=source, size=8, color="navy", alpha=0.5)
            hover = HoverTool(tooltips=[("Index", "@desc"), (numeric_cols[0], "@x"), (numeric_cols[1], "@y")])
            p.add_tools(hover)
            save(p)
            
        logging.info("All visualizations saved successfully.")
    except Exception as e:
        raise DataProcessingError(f"Error during plotting: {e}")
