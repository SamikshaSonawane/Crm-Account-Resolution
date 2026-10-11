from intake_reader import split_intake_rows
from intake_reader import normalize_name
from intake_reader import next_request_number
from intake_reader import assign_request_ids

fake_records = [
    {"account_name_submitted": "Adobe", "request_status": "New"},
    {"account_name_submitted": "", "request_status": "New"},
    {"account_name_submitted": "   ", "request_status": "New"},
    {"account_name_submitted": "Zoom", "request_status": "Approved"},
    {"account_name_submitted": "Acme", "request_status": "New "},
]

eligible, incomplete, skipped = split_intake_rows(fake_records)

assert len(eligible) == 2, eligible
assert len(incomplete) == 2, incomplete
assert len(skipped) == 1, skipped
assert eligible[0]["sheet_row"] == 2
assert incomplete[0]["sheet_row"] == 3

assert normalize_name("Google") == "google"
assert normalize_name("  GOOGLE ") == "google"
assert normalize_name("Acme   Corp.") == "acme corp"
assert normalize_name("Coca-Cola") == "coca cola"
assert normalize_name(None) == ""
assert normalize_name("Adobe") == normalize_name("adobe")

assert next_request_number([]) == 1
assert next_request_number(["", "REQ-0007", "junk"]) == 8

rows = [{"request_id": ""}, {"request_id": "REQ-0003"}, {"request_id": ""}]
out = assign_request_ids(rows, ["REQ-0003"])
assert [r["request_id"] for r in out] == ["REQ-0004", "REQ-0003", "REQ-0005"]
assert rows[0]["request_id"] == ""   # original untouched

print("All checks passed")