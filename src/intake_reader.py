import re

NEW_STATUS = "New"

REQUIRED_COLUMNS = [
    "account_name_submitted",
    "submitted_by",
    "request_status",
]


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

        if status != NEW_STATUS:
            skipped.append(item)
        elif is_blank(record.get("account_name_submitted", "")):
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