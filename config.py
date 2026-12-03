import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "output"
OUTPUT_DIR.mkdir(exist_ok=True)
VOICE = os.getenv("TTS_VOICE", "ar-SA-HamedNeural")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
