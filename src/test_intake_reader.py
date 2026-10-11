from intake_reader import split_intake_rows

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

print("All checks passed")