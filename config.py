import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings:
    # Read the Gemini API Key from the environment
    # Default is empty string just in case it's completely missing,
    # but the service will reject if not properly configured.
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")

settings = Settings()
