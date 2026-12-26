def find_stored_row(rows, request_id):
    for position, row in enumerate(rows):
        if row.get("request_id") == request_id:
            return position + 2, row
    return None, None
