import os
from dotenv import load_dotenv
from pathlib import Path
from dataclasses import dataclass

BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / '.env'
ALLOWER_VIDEO_FORMATS = [144,240,720,1080,1440]

if ENV_PATH.exists():
    load_dotenv(ENV_PATH)

@dataclass
class Settings:
    BOT_TOKEN = os.getenv('BOT_TOKEN','')
    DOWNLOAD_DIR = BASE_DIR / 'downloads'

settings = Settings()
settings.DOWNLOAD_DIR.mkdir(parents=True,exist_ok=True) 