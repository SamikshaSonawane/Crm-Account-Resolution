from sheet_writer import build_updates

headers = [
    "request_id", "account_name_submitted", "industry_submitted",
    "country_submitted", "city_submitted", "sales_rep_notes",
    "submitted_by", "request_status", "normalized_account_name",
    "duplicate_intake_flag", "primary_request_id", "duplicate_intake_reason",
]

dup = [{
    "sheet_row": 3,
    "request_id": "REQ-0002",
    "request_status": "Duplicate Intake Request",
    "normalized_account_name": "adobe",
    "duplicate_intake_flag": "Yes",
    "primary_request_id": "REQ-0001",
    "duplicate_intake_reason": "Same normalized name as REQ-0001",
}]
updates = build_updates(dup, headers)
assert len(updates) == 6
assert updates[0] == {"range": "A3", "values": [["REQ-0002"]]}
assert updates[1] == {"range": "H3", "values": [["Duplicate Intake Request"]]}
assert updates[2]["range"] == "I3"
assert updates[5] == {"range": "L3", "values": [["Same normalized name as REQ-0001"]]}

inc = [{"sheet_row": 7, "request_id": "REQ-0006",
        "request_status": "Incomplete - Returned to Sales Rep"}]
assert len(build_updates(inc, headers)) == 2

print("All checks passed")