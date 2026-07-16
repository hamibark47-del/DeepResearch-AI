import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    MODEL_NAME = "llama-3.3-70b-versatile"

    APP_NAME = "DeepResearch AI"

    VERSION = "1.0.0"


settings = Settings()
