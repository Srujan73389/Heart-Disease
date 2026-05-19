"""
Custom exceptions for the heart disease prediction project.
"""

class DataProcessingError(Exception):
    """Custom exception raised for errors in data processing."""
    pass

class ModelTrainingError(Exception):
    """Custom exception raised for errors during model training."""
    pass

class FileOperationError(Exception):
    """Custom exception raised for errors in filesystem operations."""
    pass
