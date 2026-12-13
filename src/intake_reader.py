import re

NEW_STATUS = "New"

REQUIRED_COLUMNS = [
    "account_name_submitted",
    "submitted_by",
    "request_status",
]

GENERATED_COLUMNS = [
    "request_id",
    "normalized_account_name",
    "duplicate_intake_flag",
    "primary_request_id",
    "duplicate_intake_reason",
]

INCOMPLETE_STATUS = "Incomplete - Returned to Sales Rep"


def is_blank(value):
    """True if the cell is empty or only spaces."""
    return str(value).strip() == ""


def check_headers(headers):
    """Stop early if a required column is missing or misspelled."""
    missing = [col for col in REQUIRED_COLUMNS if col not in headers]
    if missing:
        raise ValueError(f"Intake_Requests is missing columns: {missing}")


def split_intake_rows(records):
    """Sort rows into eligible, incomplete and skipped.

    records: list of dicts, one per sheet row (header row excluded).
    Each returned item gets 'sheet_row' (the real row number in the Sheet),
    which we need in L6 to write results back to the right row.
    """
    eligible, incomplete, skipped = [], [], []

    for position, record in enumerate(records):
        item = dict(record)
        item["sheet_row"] = position + 2  # row 1 is the header

        status = str(record.get("request_status", "")).strip()

        if status.lower() != NEW_STATUS.lower():
            skipped.append(item)
            continue  # only process new requests

        item["request_status"] = NEW_STATUS  # normalize capitalization

        if is_blank(record.get("account_name_submitted", "")):
            incomplete.append(item)
        else:
            eligible.append(item)

    return eligible, incomplete, skipped

def normalize_name(name):
    """trim, lowercase, replace punctuation with space, collapse spaces"""
    text = str(name or "").strip().lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def next_request_number(existing_ids):
    """Highest REQ-#### number found, plus 1. Ignores blanks and odd values."""
    highest = 0
    for rid in existing_ids:
        match = re.fullmatch(r"REQ-(\d+)", str(rid or "").strip())
        if match:
            highest = max(highest, int(match.group(1)))
    return highest + 1


def assign_request_ids(rows, existing_ids):
    """Return copies of rows with request_id filled. Existing IDs are kept."""
    n = next_request_number(existing_ids)
    result = []
    for row in rows:
        new_row = dict(row)
        if is_blank(new_row.get("request_id")):
            new_row["request_id"] = f"REQ-{n:04d}"
            n += 1
        result.append(new_row)
    return result

def flag_duplicate_intake(rows):
    """Mark later rows with the same normalized name as duplicates.

    rows: eligible rows in sheet order, each with request_id.
    First row with a name = primary. Later rows link to it.
    Returns copies; the input is not changed.
    """
    first_seen = {}  # normalized name -> request_id of the primary
    result = []

    for row in rows:
        new_row = dict(row)
        key = new_row.get("normalized_account_name") or normalize_name(
            new_row.get("account_name_submitted")
        )
        new_row["normalized_account_name"] = key

        if key in first_seen:
            primary_id = first_seen[key]
            new_row["duplicate_intake_flag"] = "Yes"
            new_row["primary_request_id"] = primary_id
            new_row["duplicate_intake_reason"] = (
                f"Same normalized name as {primary_id}"
            )
            new_row["request_status"] = "Duplicate Intake Request"
        else:
            first_seen[key] = new_row["request_id"]
            new_row["duplicate_intake_flag"] = "No"
            new_row["primary_request_id"] = ""
            new_row["duplicate_intake_reason"] = ""

        result.append(new_row)

    return result
def check_generated_columns(headers):
    """Stop early if a column Python writes to is missing."""
    missing = [col for col in GENERATED_COLUMNS if col not in headers]
    if missing:
        raise ValueError(f"Intake_Requests is missing generated columns: {missing}")


def mark_incomplete(rows):
    """Return copies of incomplete rows with the spec status set."""
    result = []
    for row in rows:
        new_row = dict(row)
        new_row["request_status"] = INCOMPLETE_STATUS
        result.append(new_row)
    return result