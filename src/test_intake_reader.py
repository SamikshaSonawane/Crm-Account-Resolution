from intake_reader import split_intake_rows
from intake_reader import normalize_name
from intake_reader import next_request_number
from intake_reader import assign_request_ids
from intake_reader import flag_duplicate_intake
from intake_reader import check_generated_columns, mark_incomplete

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

dup_rows = [
    {"request_id": "REQ-0001", "account_name_submitted": "Adobe"},
    {"request_id": "REQ-0002", "account_name_submitted": "Microsoft"},
    {"request_id": "REQ-0003", "account_name_submitted": "adobe"},
    {"request_id": "REQ-0004", "account_name_submitted": " ADOBE. "},
]
out = flag_duplicate_intake(dup_rows)
assert [r["duplicate_intake_flag"] for r in out] == ["No", "No", "Yes", "Yes"]
assert [r["primary_request_id"] for r in out] == ["", "", "REQ-0001", "REQ-0001"]
assert out[2]["request_status"] == "Duplicate Intake Request"
assert out[2]["duplicate_intake_reason"] == "Same normalized name as REQ-0001"
assert "duplicate_intake_flag" not in dup_rows[0]  # original untouched


good = ["request_id", "normalized_account_name", "duplicate_intake_flag",
        "primary_request_id", "duplicate_intake_reason", "extra"]
check_generated_columns(good)  # must not raise

try:
    check_generated_columns(["request_id", "normalized_account_name"])
    raise AssertionError("should have raised")
except ValueError as e:
    assert "duplicate_intake_flag" in str(e)

inc = [{"request_id": "REQ-0006", "request_status": "New", "sheet_row": 7}]
out = mark_incomplete(inc)
assert out[0]["request_status"] == "Incomplete - Returned to Sales Rep"
assert inc[0]["request_status"] == "New"  # original untouched

rows = [{"account_name_submitted": "Adobe", "request_status": "NEW"}]
eligible, incomplete, skipped = split_intake_rows(rows)

assert len(eligible) == 1
assert eligible[0]["request_status"] == "New"

print("All checks passed")