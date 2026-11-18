"""
MALIN - extractionPipeline-TxtStyle

Hybrid Vision-Language Extraction for Inclusive and Accessible Educational Content

Authors:
    Mohamed Amine Lasheb
    Olivier Pons
    Isabelle Barbet
    Caroline Huron

Publication:
    DB&IS 2026, pp. 234-248
    DOI: 10.1007/978-3-032-30863-4_15
    HAL: hal-05676837
"""

# config.py
import os
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
WORK_DIR = Path(os.environ.get("PIPELINE_WORK_DIR", PROJECT_DIR)).resolve()
STYLE_MODE = os.environ.get("PIPELINE_STYLE_MODE", "false").lower() == "true"
API_KEYS_PATH = Path(os.environ.get("PIPELINE_API_KEYS_FILE", PROJECT_DIR / "apikey-all.txt"))
KEY_USAGE_PATH = Path(os.environ.get("PIPELINE_USAGE_DB", PROJECT_DIR / ".gemini-key-usage.sqlite3"))

# The local fallback keeps the original Windows checkout usable. Docker bundles
# the same weights under /app/models instead, with no host-specific paths.
_bundled_yolo = PROJECT_DIR / "models" / "detImages.pt"
_legacy_yolo = Path(r"C:\Users\lasheb\PycharmProjects\MALIN-extraction-with-images\models\detImages.pt")
YOLO_MODEL_PATH = Path(os.environ.get(
    "PIPELINE_YOLO_MODEL", _bundled_yolo if _bundled_yolo.exists() else _legacy_yolo,
))

