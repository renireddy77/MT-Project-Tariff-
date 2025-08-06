# app/config.py
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the OpenAI key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")