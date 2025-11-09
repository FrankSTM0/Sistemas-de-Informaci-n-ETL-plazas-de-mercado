# utils.py
import os
import logging
from datetime import datetime

LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"

def setup_logging(output_dir: str, level=logging.INFO):
    os.makedirs(output_dir, exist_ok=True)
    logfile = os.path.join(output_dir, f"plazas_etl_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log")
    logging.basicConfig(filename=logfile, level=level, format=LOG_FORMAT)
    # also log to console
    console = logging.StreamHandler()
    console.setFormatter(logging.Formatter(LOG_FORMAT))
    logging.getLogger().addHandler(console)

def ensure_dir(path: str):
    os.makedirs(path, exist_ok=True)
    return path

def safe_path(directory: str, filename: str) -> str:
    ensure_dir(directory)
    return os.path.join(directory, filename)
