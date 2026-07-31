# config/settings.py

import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# OpenAI API Key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# App Configuration
APP_NAME = "AI Product Information Extraction"
APP_VERSION = "1.0.0"

# Upload Folder
UPLOAD_FOLDER = "uploads"

# Output Folder
OUTPUT_FOLDER = "output"