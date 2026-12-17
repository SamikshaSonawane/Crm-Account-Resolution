def decide_final_status(confidence, api_class, duplicate_risk):
    """One status per request. Rules run top to bottom; the first match wins."""
    if not confidence:                      # None or "" = no name hit
        return "No Match"
    if confidence == "Low":
        return "Needs More Information from Sales Rep"
    if api_class == "API/Error":
        return "API/Error"
    if api_class in ("Partial Match", "No Match"):
        return "Sales Ops Review Required"
    if confidence == "Medium" or duplicate_risk in ("High", "Possible"):
        return "Sales Ops Review Required"
    if (confidence == "High" and api_class == "Successful Match"
            and duplicate_risk == "None"):
        return "Ready for Salesforce Update"
    return "Sales Ops Review Required"      # safe default