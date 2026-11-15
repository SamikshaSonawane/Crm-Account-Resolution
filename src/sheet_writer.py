from gspread.utils import rowcol_to_a1

# Columns Python may write. Order here = order of the updates.
WRITE_COLUMNS = [
    "request_id",
    "request_status",
    "normalized_account_name",
    "duplicate_intake_flag",
    "primary_request_id",
    "duplicate_intake_reason",
]


def build_updates(rows, headers):
    """Turn processed rows into a list of single-cell updates.

    Only columns the row actually has are written, so an incomplete row
    (no normalized name, no flag) never blanks out anything.
    """
    updates = []
    for row in rows:
        for col_name in WRITE_COLUMNS:
            if col_name not in row:
                continue
            col_number = headers.index(col_name) + 1  # sheet columns start at 1
            cell = rowcol_to_a1(row["sheet_row"], col_number)
            updates.append({"range": cell, "values": [[row[col_name]]]})
    return updates