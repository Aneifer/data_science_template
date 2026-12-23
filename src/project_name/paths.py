"""Paths of the project folders, independent of where a script or notebook is started."""

from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_DIR / "data"
RAW_DATA = DATA_DIR / "01_raw"
INTERMEDIATE_DATA = DATA_DIR / "02_intermediate"
PROCESSED_DATA = DATA_DIR / "03_processed"
MODELS = DATA_DIR / "04_models"
MODEL_OUTPUT = DATA_DIR / "05_model_output"
REPORTING = DATA_DIR / "06_reporting"
