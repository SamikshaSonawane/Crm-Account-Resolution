from intake_reader import check_headers, split_intake_rows
from sheets_client import get_workbook

spreadsheet = get_workbook()

worksheet = spreadsheet.worksheet("Intake_Requests")

worksheet = spreadsheet.worksheet("Intake_Requests")

check_headers(worksheet.row_values(1))
records = worksheet.get_all_records()

eligible, incomplete, skipped = split_intake_rows(records)

print(f"Total rows read: {len(records)}")
print(f"Eligible:   {len(eligible)}")
print(f"Incomplete: {len(incomplete)}")
print(f"Skipped:    {len(skipped)}")

for row in eligible:
    print(row["sheet_row"], row["account_name_submitted"])