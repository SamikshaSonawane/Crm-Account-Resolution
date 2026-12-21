import sys
from intake_reader import (
    check_headers, split_intake_rows, assign_request_ids, flag_duplicate_intake,
)
from select_candidate import select_candidate
from duplicate_check import check_all_accounts
from enrich import CallCapReached, enrich, CallCapReached, CappedFetch
from sheets_client import get_workbook
from abstract_client import fetch_company

MAX_CALLS = 3
live = "--call" in sys.argv

wb = get_workbook()
intake = wb.worksheet("Intake_Requests")
reference = wb.worksheet("Candidate_Company_Reference")
accounts_ws = wb.worksheet("Existing_Salesforce_Accounts")

check_headers(intake.row_values(1))
records = intake.get_all_records()
candidates = reference.get_all_records()
accounts = accounts_ws.get_all_records()

eligible, _, _ = split_intake_rows(records)
existing_ids = [r.get("request_id", "") for r in records]
rows = flag_duplicate_intake(assign_request_ids(eligible, existing_ids))

attempted = []   # domains that enrich tried to fetch


def dry_fetch(domain):
    attempted.append(domain)
    return None, None, "dry run"   # no API call is made

fetch_fn = CappedFetch(fetch_company, MAX_CALLS) if live else dry_fetch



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
    print(f"\nLIVE RUN: {fetch_fn.calls} call(s) made. ")
else:
    print(f"\nWould make {len(attempted)} call(s). DRY RUN: nothing was sent.")