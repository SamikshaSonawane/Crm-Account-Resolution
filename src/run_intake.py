import sys
import gspread

from intake_reader import (
    check_headers,
    check_generated_columns,
    split_intake_rows,
    normalize_name,
    assign_request_ids,
    flag_duplicate_intake,
    mark_incomplete,
)
from sheet_writer import build_updates
from sheets_client import get_workbook

write_mode = "--write" in sys.argv

spreadsheet = get_workbook()
worksheet = spreadsheet.worksheet("Intake_Requests")

headers = worksheet.row_values(1)
check_headers(headers)
check_generated_columns(headers)
records = worksheet.get_all_records()

eligible, incomplete, skipped = split_intake_rows(records)

print(f"Total rows read: {len(records)}")
print(f"Eligible:   {len(eligible)}")
print(f"Incomplete: {len(incomplete)}")
print(f"Skipped:    {len(skipped)}")

# request_id and normalization
all_rows = eligible + incomplete + skipped
existing_ids = [r.get("request_id", "") for r in all_rows]

eligible = assign_request_ids(eligible, existing_ids)
incomplete = assign_request_ids(
    incomplete, existing_ids + [r["request_id"] for r in eligible]
)

for r in eligible:
    r["normalized_account_name"] = normalize_name(r["account_name_submitted"])

# duplicate flags and incomplete status
eligible = flag_duplicate_intake(eligible)
incomplete = mark_incomplete(incomplete)

# build the changes (skipped rows are never included)
updates = build_updates(eligible + incomplete, headers)

print(f"Updates prepared: {len(updates)}")
for u in updates:
    print(u["range"], u["values"][0][0])

if not write_mode:
    print("DRY RUN: nothing written. Add --write to write to the Sheet.")
else:
    try:
        worksheet.batch_update(updates, value_input_option="RAW")
    except gspread.exceptions.APIError as e:
        print(f"WRITE FAILED. Stopping. Details: {e}")
        sys.exit(1)
    print(f"Write complete: {len(updates)} cell updates sent.")