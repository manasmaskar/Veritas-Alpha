import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables (API Keys)
load_dotenv()

# Project Root
PROJ_ROOT = Path(__file__).resolve().parents[1]

# Data Directories
DATA_DIR = PROJ_ROOT / "data"
RAW_DIR = DATA_DIR / "01_raw"
INTERMEDIATE_DIR = DATA_DIR / "02_intermediate"
PROCESSED_DIR = DATA_DIR / "03_processed"

# Model Directories
MODELS_DIR = PROJ_ROOT / "models"

# Global Constants
START_DATE = "2014-01-01"
END_DATE = "2023-12-31" # Training cutoff
VALIDATION_YEAR = "2024"
TEST_START = "2025-01-01"

# Random Seed for Reproducibility
RANDOM_SEED = 42

# Feature Columns (To be populated later)
TARGET_COL = "is_downgrade"

print(f"Project initialized at: {PROJ_ROOT}")