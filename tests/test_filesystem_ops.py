import pytest
import os
from pathlib import Path
from src.filesystem_ops import setup_directories, clean_directory

def test_setup_directories(tmp_path):
    base_dir = str(tmp_path)
    setup_directories(base_dir)
    
    assert (Path(base_dir) / "data" / "raw").exists()
    assert (Path(base_dir) / "results").exists()

def test_clean_directory(tmp_path):
    d = tmp_path / "test_dir"
    d.mkdir()
    f = d / "file.txt"
    f.write_text("hello")
    
    clean_directory(str(d))
    assert not f.exists()
    assert d.exists()
