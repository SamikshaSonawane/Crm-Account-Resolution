import os
from dotenv import load_dotenv

load_dotenv()

def get_required(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing environment variable: {name}. Check your .env file.")
    return value

SERVICE_ACCOUNT_FILE = get_required("SERVICE_ACCOUNT_FILE")
SHEET_ID = get_required("SHEET_ID")