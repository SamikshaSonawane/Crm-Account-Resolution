import sys
from intake_reader import (
    split_intake_rows, flag_duplicate_intake, is_blank
)
from select_candidate import select_candidate
from duplicate_check import check_all_accounts
from enrich import CallCapReached, enrich, CallCapReached, CappedFetch
from sheets_client import get_workbook
from abstract_client import fetch_company
from final_status import decide_final_status
from sheet_checks import check_columns

MAX_CALLS = 3
live = "--call" in sys.argv


wb = get_workbook()
intake = wb.worksheet("Intake_Requests")
reference = wb.worksheet("Candidate_Company_Reference")
accounts_ws = wb.worksheet("Existing_Salesforce_Accounts")

INTAKE_COLUMNS = ["request_id", "account_name_submitted", "industry_submitted", "country_submitted", "submitted_by", "request_status"]
REFERENCE_COLUMNS = ["candidate_id", "company_name", "domain", "industry", "country"]
ACCOUNT_COLUMNS = ["salesforce_id", "company_name", "website"]

check_columns(intake.row_values(1), INTAKE_COLUMNS, "Intake_Requests")
check_columns(reference.row_values(1), REFERENCE_COLUMNS, "Candidate_Company_Reference")
check_columns(accounts_ws.row_values(1), ACCOUNT_COLUMNS, "Existing_Salesforce_Accounts")

#check_headers(intake.row_values(1))
records = intake.get_all_records()
candidates = reference.get_all_records()
accounts = accounts_ws.get_all_records()

eligible, _, _ = split_intake_rows(records)

missing_rows = []
for row in eligible:
    if is_blank(row.get("request_id")):
        missing_rows.append(row["sheet_row"])

if missing_rows:
    raise ValueError(f"Missing request_id on sheet rows {missing_rows}. Run run_intake.py --write first.")
print("No rows found with blank IDs")

rows = flag_duplicate_intake(eligible)

attempted = []   # domains that enrich tried to fetch


def dry_fetch(domain):
    attempted.append(domain)
    return None, None, "dry run"   # no API call is made

def live_fetch(domain):
    status_code, body, error = fetch_company(domain)  # make the real call
    print(f"  API: {domain} status={status_code} error={error or '-'}")
    if body:                               # only when there is data
        for field in ["company_name", "industry", "country"]:
            print(f"    {field}: {body.get(field)}")
    return status_code, body, error                            # same three things enrich expects

fetch_fn = CappedFetch(live_fetch, MAX_CALLS) if live else dry_fetch



for row in rows:
    if row["duplicate_intake_flag"] == "Yes":
        continue

    result = select_candidate(row, candidates)
    chosen = result["candidate"]
    risk = check_all_accounts(chosen, accounts)

    before = len(attempted)
    
    try:
        api_class, body, skip_note = enrich(chosen, risk["duplicate_risk"], fetch=fetch_fn)
    except CallCapReached:
        print(f"Call cap reached ({row['request_id']}). Stopping further calls.")
        for r in rows[rows.index(row):]:
            if r["duplicate_intake_flag"] == "No":
                print(f"NOT PROCESSED: {r['request_id']}")
        break


    if len(attempted) > before:
        print(f"WOULD CALL: {row['request_id']} {attempted[-1]}")
    elif api_class:
        print(f"CALLED: {row['request_id']} {chosen['domain']} -> {api_class}")
    elif skip_note:
        print(f"SKIPPED: {row['request_id']} {skip_note}")

    if live:
        status, reason = decide_final_status(result["confidence"], api_class, risk["duplicate_risk"])
        print(f"\n{row['request_id']} FINAL: {status} | {reason}")
    

if live:
    print(f"\nLIVE RUN: {fetch_fn.calls} call(s) made. ")
else:
    print(f"\nWould make {len(attempted)} call(s). DRY RUN: nothing was sent.")