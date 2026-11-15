# CRM Account Resolution and Enrichment Workflow (Google Sheets MVP)

Sales Reps submit incomplete or repeated Account requests. This workflow
cleans up the intake list before anyone spends time on it. It is
human-in-the-loop by design: nothing is written to a CRM.

**Status:** Module 1 complete (intake processing). Candidate matching,
Abstract API enrichment, audit logging and Salesforce are not built yet.
Full design: see the flagship spec.

## What works today
- Reads the Intake_Requests tab and processes only rows with status "New"
- Assigns a stable request_id (REQ-0001, REQ-0002, ...); existing IDs are never renumbered
- Normalizes account names (trim, lowercase, punctuation to space, collapse spaces)
- Flags duplicate intake requests (exact normalized match); later rows link to the first via primary_request_id
- Marks rows with a blank account name "Incomplete - Returned to Sales Rep"
- Writes results back in one batch call; dry run is the default

## Setup
1. Python 3.13, then `python -m venv .venv` and activate it
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill in SERVICE_ACCOUNT_FILE and SHEET_ID
4. Share the Google Sheet with the service account as Editor

The service-account key is kept outside the repo. `.env` is git-ignored.

## How to run
    python src/run_intake.py          # dry run, writes nothing
    python src/run_intake.py --write  # writes to the Sheet
    python src/test_intake_reader.py
    python src/test_sheet_writer.py

## Test results (mock data)
Seven rows in the sample sheet, each there for a reason:

| Row | Purpose | Expected result |
|---|---|---|
| Adobe | Normal request | Eligible, primary, REQ-0001 |
| adobe | Duplicate intake test | Flagged Yes, linked to REQ-0001 |
| Microsoft, Acme, CloudNova Analytics | Normal requests, No duplicate | Eligible, flag No |
| Blank account name | Incomplete test | "Incomplete - Returned to Sales Rep" |
| Zoom | Skipped-row test (status is not "New") | Never read as eligible, never written |

First run on the fresh sheet: 5 eligible, 1 incomplete, 1 skipped (test result on
mock data). Rerun after the write: 4 eligible, 0 incomplete, 3 skipped, because
rows already moved out of "New" are skipped. IDs and values do not change.

## Design choices
- Business rules (intake_reader.py) are separate from Google Sheets calls
  (sheets_client.py, sheet_writer.py), so rules are tested on fake data.
- Dry run by default, because a bad batch write to a shared sheet is hard to undo.
- Skipped rows (any status other than "New") are never written to.
- Writes use RAW mode so values are stored exactly as sent, not interpreted by Sheets.
- The script stops early if a required or generated column is missing from the
  header, and stops cleanly if the Sheets write fails (no silent partial runs).

## Known limits
- Duplicates are checked only within the current batch, not against past requests
- Exact normalized name match only; "Adobe Inc" vs "adobe" is not caught
- Status match is case-sensitive; "new" or "NEW" is skipped silently
- Rows with a status other than "New" are not touched. The Zoom test row has a blank request_id for this reason. A real flow would not produce that; whether to fix the row or add an Audit_Log anomaly check is an open decision for Module 2.

## What broke
- **Pasted a new function inside another function.** Symptom: flags were wrong,
  then the function returned None. Cause: indentation is scope. Fix: `def` at
  column 0, return at the function level. Prevention: run the tests after every paste.
- **Placeholder "..." left in run_intake.py.** Symptom: AttributeError on
  'ellipsis'. Fix: replaced with get_workbook(). Prevention: search the file
  for "..." before running.
- **Import line missing new functions.** Fix: added them. Prevention: add the import in the same step as the function.
- **requirements.txt looked empty in the editor.** Cause: stale editor view.
  Fix: checked with Get-Content. Prevention: verify with the terminal, not the editor.