"""Caminhos e constantes compartilhados pelos notebooks."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
MODELS = ROOT / "models"
FIGURES = ROOT / "reports" / "figures"

RAW_FILE = DATA_RAW / "desafio_nps_fase_1.csv"
SEED = 42
