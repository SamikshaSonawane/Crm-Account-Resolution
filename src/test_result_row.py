from result_row import candidate_fields, outcome_fields,build_result_row

# Test 1: a candidate was selected
adobe = {
    "candidate": {"candidate_id": "C1", "company_name": "Adobe",
                  "domain": "adobe.com"},
    "confidence": "High",
    "name_similarity_score": 1.0,
}

row = candidate_fields(adobe)
assert row == {
    "selected_candidate_id": "C1",
    "selected_candidate_name": "Adobe",
    "selected_candidate_domain": "adobe.com",
    "candidate_match_confidence": "High",
    "name_similarity_score": 1.0,
}, row

# Test 2: Low, no candidate
low_match = {
    "candidate": None,
    "confidence": "Low",
    "name_similarity_score": None,
}

row = candidate_fields(low_match)
assert row == {
    "selected_candidate_id": "",
    "selected_candidate_name": "",
    "selected_candidate_domain": "",
    "candidate_match_confidence": "Low",
    "name_similarity_score": "",
}, row

risk = {"duplicate_risk": "High",
        "duplicate_risk_reason": "High: Microsoft",
        "matched_salesforce_id": "001TEST000001"
}

row = outcome_fields(risk, "Sales Ops Review Required","High duplicate risk", "API skipped")
assert row["review_reason"] == "High duplicate risk | API skipped", row

row = outcome_fields(risk, "Ready for Salesforce Update","All checks passed", "")
assert row["review_reason"] == "All checks passed", row

row = outcome_fields(risk, "Sales Ops Review Required","High duplicate risk", "API skipped")
assert row == {
    # you write the five keys and expected values
    "review_reason": "High duplicate risk | API skipped",
    "duplicate_risk": "High",
    "duplicate_risk_reason":"High: Microsoft",
    "matched_salesforce_id": "001TEST000001",
    "final_status": "Sales Ops Review Required"
}, row

COLUMNS = """request_id selected_candidate_id selected_candidate_name
selected_candidate_domain candidate_match_confidence name_similarity_score
duplicate_risk duplicate_risk_reason matched_salesforce_id api_company_name
api_industry api_country api_city api_employee_count api_linkedin_url
api_response_classification final_status review_reason processed_at""".split()

clean = {"duplicate_risk": "None", "duplicate_risk_reason": "",
         "matched_salesforce_id": ""}
stored = {"api_company_name": "Adobe",
          "api_response_classification": "Successful Match"}

row = build_result_row("REQ-0001", adobe, clean, "Ready for Salesforce Update",
                       "All checks passed", "", "", None, stored, True, "T1")

assert set(row) == set(COLUMNS), set(row) ^ set(COLUMNS)
assert len(row) == 19, len(row)
assert row["api_company_name"] == "Adobe", row
assert row["api_response_classification"] == "Successful Match", row

print("All checks passed")