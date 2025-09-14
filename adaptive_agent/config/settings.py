import os
from dotenv import load_dotenv

# Load environment variables from .env in the project root
env_path = os.path.join(os.path.dirname(__file__), "..", "..", ".env")
load_dotenv(dotenv_path=env_path)

APP_NAME = os.getenv("APP_NAME", "Adaptive Agent")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")

# Debug print to confirm key is loaded
print("🔑 Loaded GOOGLE_API_KEY:",
      GOOGLE_API_KEY[:6] + "..." if GOOGLE_API_KEY else "MISSING")
