import os
import requests
from dotenv import load_dotenv

load_dotenv()
URL = "https://companyenrichment.abstractapi.com/v2"


def fetch_company(domain):
    """Return (status_code, body, error_message)."""
    api_key = os.getenv("ABSTRACT_API_KEY")
    if not api_key:
        raise ValueError("ABSTRACT_API_KEY is missing from .env")
    try:
        response = requests.get(
            URL, params={"api_key": api_key, "domain": domain}, timeout=15
        )
    except requests.RequestException as e:
        return None, None, type(e).__name__  # full text can contain the key
    if response.status_code != 200:
        return response.status_code, None, f"HTTP {response.status_code}"
    try:
        body = response.json()
    except ValueError:
        return 200, None, "Response was not JSON"
    return 200, body, ""