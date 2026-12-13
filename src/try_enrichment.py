from abstract_client import fetch_company
from response_classifier import classify_response

status_code, body, error = fetch_company("microsoft.com")
print("HTTP status:", status_code)
print("Error:", error or "-")
print("Class:", classify_response(status_code, body))

if body:
    for field in ["company_name", "industry", "country"]:
        print(f"{field}: {body.get(field)}")