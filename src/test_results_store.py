from results_store import find_stored_row

rows = [{"request_id": "REQ-0001"}, {"request_id": "REQ-0003"}]

assert find_stored_row(rows, "REQ-0003") == (3, rows[1])
assert find_stored_row(rows, "REQ-0004") == (None, None)
assert find_stored_row([], "REQ-0001") == (None, None)

print("All checks passed")