import os
import shutil
from pathlib import Path
import logging
from src.exceptions import FileOperationError

def setup_directories(base_path: str = ".") -> None:
    """Creates a structured output directory."""
    dirs_to_create = [
        "data/raw",
        "data/processed",
        "results",
        "plots",
        "logs"
    ]
    try:
        for d in dirs_to_create:
            dir_path = Path(base_path) / d
            dir_path.mkdir(parents=True, exist_ok=True)
            logging.info(f"Directory ready: {dir_path}")
    except Exception as e:
        raise FileOperationError(f"Failed to create directories: {e}")

def clean_directory(dir_path: str) -> None:
    """Removes all files in a directory."""
    path = Path(dir_path)
    if path.exists():
        try:
            for item in path.iterdir():
                if item.is_file():
                    item.unlink()
                elif item.is_dir():
                    shutil.rmtree(item)
            logging.info(f"Cleaned directory: {dir_path}")
        except Exception as e:
            raise FileOperationError(f"Failed to clean directory {dir_path}: {e}")
