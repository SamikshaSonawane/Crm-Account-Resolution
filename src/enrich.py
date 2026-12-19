from abstract_client import fetch_company
from response_classifier import classify_response


def enrich(candidate, duplicate_risk, fetch=fetch_company):
    """Return (api_class, body, skip_note). Blank api_class = not called."""
    if candidate is None:
        return "", None, ""
    if duplicate_risk == "High":
        return "", None, "API skipped: domain already in Salesforce"
    if not candidate.get("domain"):
        return "", None, "API skipped: candidate has no domain"
    status_code, body, _ = fetch(candidate["domain"])
    return classify_response(status_code, body), body, ""

class CallCapReached(Exception):
    """Raised before a call that would go over the cap."""


class CappedFetch:
    def __init__(self, fetch, max_calls):
        self.fetch = fetch
        self.max_calls = max_calls
        self.calls = 0

    def __call__(self, domain):
        if self.calls >= self.max_calls:
            raise CallCapReached(f"Cap of {self.max_calls} calls reached")
        self.calls += 1
        return self.fetch(domain)