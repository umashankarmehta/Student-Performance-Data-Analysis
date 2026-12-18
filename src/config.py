"""Read project settings from .env with sensible defaults."""
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")

def _path_from_env(name: str, default: str) -> Path:
    path = Path(os.getenv(name, default))
    return path if path.is_absolute() else ROOT_DIR / path

DATA_FILE = _path_from_env("DATA_FILE", "data/raw/students.csv")
OUTPUT_DIR = _path_from_env("OUTPUT_DIR", "outputs")
PROCESSED_DIR = _path_from_env("PROCESSED_DIR", "data/processed")
CHART_DIR = OUTPUT_DIR / "charts"
REPORT_DIR = OUTPUT_DIR / "reports"

SUBJECT_COLUMNS = ["math", "science", "english", "computer"]
PASS_MARK = float(os.getenv("PASS_MARK", "40"))
MISSING_VALUE_STRATEGY = os.getenv("MISSING_VALUE_STRATEGY", "median").strip().lower()
CHART_DPI = int(os.getenv("CHART_DPI", "150"))
TOP_STUDENTS = int(os.getenv("TOP_STUDENTS", "5"))
