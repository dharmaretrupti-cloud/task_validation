import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

ACEINT_TOKEN = os.getenv("ACEINT_TOKEN")

INTERVIEW_PLAN_URL = os.getenv("INTERVIEW_PLAN_URL")