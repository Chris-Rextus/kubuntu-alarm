# src/alarm/config.py

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    ALARM_MINUTES: int = int(os.getenv("ALARM_MINUTES", 1))
    MP3_PATH: str = os.path.join(
        BASE_DIR,
        os.getenv("MP3_PATH", "assets/alarm.mp3")
    )
    ALARM_SECRET: str = os.getenv("ALARM_SECRET", "secret")
    SHUTDOWN_DELAY: int = int(os.getenv("SHUTDOWN_DELAY", 120))