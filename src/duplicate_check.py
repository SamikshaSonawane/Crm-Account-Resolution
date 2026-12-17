from duplicate_risk import account_risk

RANK = {"None": 0, "Possible": 1, "High": 2}


def check_all_accounts(candidate, accounts):
    """Worst duplicate risk for one candidate across all accounts.

    candidate None = never checked: risk and id stay blank.
    No match in any account = checked and clean: risk is the text "None".
    """
    if candidate is None:
        return {"duplicate_risk": "", "matched_salesforce_id": "",
                "duplicate_risk_reason": ""}

    if not accounts:
        raise ValueError(
            "Existing_Salesforce_Accounts has no rows: duplicate check cannot run"
        )

    worst, matched_id, reason = "None", "", ""
    for account in accounts:
        risk = account_risk(
            candidate.get("domain"), candidate.get("company_name"),
            account.get("website"), account.get("company_name"),
        )
        if RANK[risk] > RANK[worst]:  # strictly worse, so the first match at that level is kept
            worst = risk
            matched_id = account.get("salesforce_id", "")
            reason = f"{risk}: {account.get('company_name')}"
    return {"duplicate_risk": worst, "matched_salesforce_id": matched_id,
            "duplicate_risk_reason": reason}