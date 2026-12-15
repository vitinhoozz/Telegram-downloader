import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()  # lê o arquivo .env

BASE_DIR = Path(__file__).resolve().parent
DOWNLOADS_DIR = BASE_DIR / "downloads"
DOWNLOADS_DIR.mkdir(exist_ok=True)

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
if not TELEGRAM_TOKEN:
    raise RuntimeError("TELEGRAM_TOKEN não encontrado no arquivo .env")

MAX_FILE_SIZE_MB = 50  # limite de upload de bots no Telegram