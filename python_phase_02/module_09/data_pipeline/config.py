from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "raw_data.csv"
OUTPUT_FILE = BASE_DIR / "clean_data.csv"
SUMMARY_FILE = BASE_DIR / "summary.json"
LOG_FILE = BASE_DIR / "pipeline.log"
