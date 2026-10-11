from intake_reader import (
    check_headers,
    split_intake_rows,
    normalize_name,
    assign_request_ids,
    flag_duplicate_intake
)
from sheets_client import get_workbook

spreadsheet = get_workbook()
worksheet = spreadsheet.worksheet("Intake_Requests")

check_headers(worksheet.row_values(1))
records = worksheet.get_all_records()

eligible, incomplete, skipped = split_intake_rows(records)

print(f"Total rows read: {len(records)}")
print(f"Eligible:   {len(eligible)}")
print(f"Incomplete: {len(incomplete)}")
print(f"Skipped:    {len(skipped)}")

# L4: request_id and normalization (in memory only, no write-back yet)
all_rows = eligible + incomplete + skipped
existing_ids = [r.get("request_id", "") for r in all_rows]

eligible = assign_request_ids(eligible, existing_ids)
incomplete = assign_request_ids(
    incomplete, existing_ids + [r["request_id"] for r in eligible]
)

for r in eligible:
    r["normalized_account_name"] = normalize_name(r["account_name_submitted"])
    print(
        r["sheet_row"],
        r["request_id"],
        repr(r["account_name_submitted"]),
        "->",
        repr(r["normalized_account_name"]),
    )

for r in incomplete:
    print(r["sheet_row"], r["request_id"], "INCOMPLETE")

# L5: duplicate intake flags (in memory only, no write-back yet)
eligible = flag_duplicate_intake(eligible)
print("--- Duplicate check ---")
for r in eligible:
    print(
        r["sheet_row"],
        r["request_id"],
        r["normalized_account_name"],
        r["duplicate_intake_flag"],
        r["primary_request_id"] or "-",
    )