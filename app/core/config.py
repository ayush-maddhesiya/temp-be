import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    PROJECTS_DIR = os.path.join(os.getcwd(), "projects")
    
    # CHANGE THIS FROM 2 TO 1
    MAX_CONCURRENT_AI_REQUESTS = 2
    
settings = Settings()

if not settings.GOOGLE_API_KEY:
    raise ValueError("Missing GOOGLE_API_KEY")

os.makedirs(settings.PROJECTS_DIR, exist_ok=True)