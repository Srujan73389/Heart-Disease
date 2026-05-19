from setuptools import setup, find_packages

setup(
    name="heart_disease_dsf",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "numpy",
        "scikit-learn",
        "matplotlib",
        "bokeh"
    ],
)
