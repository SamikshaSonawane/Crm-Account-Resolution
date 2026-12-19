from intake_reader import (
    check_headers, split_intake_rows, assign_request_ids, flag_duplicate_intake,
)
from select_candidate import select_candidate
from duplicate_check import check_all_accounts      # NEW
from final_status import decide_final_status        # NEW
from sheets_client import get_workbook
from enrich import enrich

REFERENCE_COLUMNS = ["candidate_id", "company_name", "domain", "industry", "country"]
ACCOUNT_COLUMNS = ["salesforce_id", "company_name", "website"]   # NEW: columns the code reads

wb = get_workbook()
intake = wb.worksheet("Intake_Requests")
reference = wb.worksheet("Candidate_Company_Reference")
accounts_ws = wb.worksheet("Existing_Salesforce_Accounts")        # NEW

# A misspelled header would make every request "No Match" with no error
check_headers(intake.row_values(1))
headers = reference.row_values(1)
missing = [c for c in REFERENCE_COLUMNS if c not in headers]
if missing:
    raise ValueError(f"Candidate_Company_Reference is missing columns: {missing}")

account_headers = accounts_ws.row_values(1)                       # NEW
missing = [c for c in ACCOUNT_COLUMNS if c not in account_headers]
if missing:
    raise ValueError(f"Existing_Salesforce_Accounts is missing columns: {missing}")

records = intake.get_all_records()
candidates = reference.get_all_records()
accounts = accounts_ws.get_all_records()                          # NEW
print(f"Candidates read: {len(candidates)}")
print(f"Salesforce accounts read: {len(accounts)}")               # NEW

eligible, _, _ = split_intake_rows(records)
existing_ids = [r.get("request_id", "") for r in records]
rows = flag_duplicate_intake(assign_request_ids(eligible, existing_ids))

for row in rows:
    if row["duplicate_intake_flag"] == "Yes":
        continue  # duplicates get no candidate lookup
    result = select_candidate(row, candidates)
    chosen = result["candidate"]

    risk = check_all_accounts(chosen, accounts)                   # NEW
    api_class, body, skip_note = enrich(chosen, risk["duplicate_risk"])
    status, reason = decide_final_status(                                  # NEW
        result["confidence"], api_class, risk["duplicate_risk"]
    )

    if skip_note:
        reason = f"{reason} | {skip_note}"
    print(f"  api_class:      {api_class or '(not called)'}")

    print(f"\n{row['request_id']} {row['account_name_submitted']}")
    print(f"  confidence:     {result['confidence'] or 'No Match'}")
    print(f"  selected:       {chosen['company_name'] if chosen else '-'}")
    print(f"  score:          {result['name_similarity_score']}")
    print(f"  reason:         {result['reason'] or '-'}")
    print(f"  duplicate_risk: {risk['duplicate_risk'] or '(blank = not checked)'}")   # NEW
    print(f"  matched_sf_id:  {risk['matched_salesforce_id'] or '-'}")                # NEW
    print(f"  final_status:   {status}")                                              # NEW
    print(f"  review_reason:  {reason}")                                              # NEW