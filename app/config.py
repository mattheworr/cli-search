import os
from dotenv import load_dotenv

# Load environment variables from .env file (if present)
load_dotenv()

# Centralize all config here
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")