def decide_final_status(confidence, api_class, duplicate_risk):
    """Return (status, reason). Rules run top to bottom; the first match wins."""
    review = "Sales Ops Review Required"

    if not confidence:
        return "No Match", "No company name matched"
    if confidence == "Low":
        return ("Needs More Information from Sales Rep",
                "Conflicting or ambiguous match")
    if api_class == "API/Error":
        return "API/Error", "API call failed. Retry"
    if api_class in ("Partial Match", "No Match"):
        return review, f"API result: {api_class}. Check domain and company"

    reasons = []   # rule 5 can have two problems
    if confidence == "Medium":
        reasons.append("Company match is not certain")
    if duplicate_risk in ("High", "Possible"):
        reasons.append(f"{duplicate_risk} duplicate risk. Compare before creating")
    if reasons:
        return review, " | ".join(reasons)

    if (confidence == "High" and api_class == "Successful Match"
            and duplicate_risk == "None"):
        return "Ready for Salesforce Update", "All checks passed"
    return review, "No rule cleared this case. Check manually"