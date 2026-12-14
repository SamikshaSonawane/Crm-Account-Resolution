from urllib.parse import urlparse
from name_matching import name_hit_layer

def normalize_domain(value):
    text = str(value or "").strip().lower()
    if text == "":
        return ""
    if "://" not in text:
        text = "https://" + text
    host = urlparse(text).hostname or ""
    return host.removeprefix("www.")

def same_domain(candidate_website, salesforce_website):
    candidate_domain = normalize_domain(candidate_website)
    if candidate_domain == "":
        return False
    return candidate_domain == normalize_domain(salesforce_website)

def similar_name(candidate_name, salesforce_name):
    forward = name_hit_layer(candidate_name, salesforce_name)
    backward = name_hit_layer(salesforce_name, candidate_name)
    return forward is not None or backward is not None

def account_risk(candidate_website, candidate_name, salesforce_website, salesforce_name):
    if same_domain(candidate_website, salesforce_website):
        return "High"
    if not same_domain(candidate_website,salesforce_website) and similar_name(candidate_name, salesforce_name):
        return "Possible"
    
    return "None"