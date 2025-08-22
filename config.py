from dotenv import load_dotenv
import os
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
APP_PORT = int(os.getenv("APP_PORT", "8000"))
UI_PORT = int(os.getenv("UI_PORT", "8501"))
