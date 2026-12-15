# Loyiha: FastAPI Fayllar Katalogi va Xavfsiz Yuklash Servisi
# Muallif: Shamuratov Jahongir Javlon o‘g‘li (1004-guruh, 10-sinf)
import os
from pathlib import Path

APP_NAME = os.getenv("APP_NAME", "FastAPI Fayllar Katalogi va Xavfsiz Yuklash Servisi")
APP_AUTHOR = "Shamuratov Jahongir Javlon o‘g‘li"
DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / "files.db"
