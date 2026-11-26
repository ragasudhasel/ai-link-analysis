
import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME = "AI-Powered Website Link Analysis API"
    APP_VERSION = "1.0.0"

    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    CRAWL_TIMEOUT = 60000
    MAX_CONTENT_LENGTH = 30000


settings = Settings()
