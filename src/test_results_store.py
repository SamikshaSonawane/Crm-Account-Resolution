from results_store import find_stored_row,target_row
from results_store import api_fields

rows = [{"request_id": "REQ-0001"}, {"request_id": "REQ-0003"}]

assert find_stored_row(rows, "REQ-0003") == (3, rows[1])
assert find_stored_row(rows, "REQ-0004") == (None, None)
assert find_stored_row([], "REQ-0001") == (None, None)

body = {"company_name": "Adobe", "industry": "Computer Software",
        "country": "United States"}
stored = {"api_company_name": "Adobe", "api_industry": "Computer Software",
          "api_country": "United States", "api_city": "",
          "api_employee_count": "", "api_linkedin_url": ""}

# A: called now
result = api_fields(body, None, False)
assert result["api_company_name"] == "Adobe", result
assert result["api_city"] == "", result
# B: reused
assert api_fields(None, stored, True) == stored
# C: never called
assert api_fields(None, None, False)["api_company_name"] == ""
# D: a stored row exists, but it is not being reused, and there is no new data
assert api_fields(None, stored, False)["api_company_name"] == ""

# E: a real stored row has more than the API columns
full_row = {**stored, "request_id": "REQ-0001",
            "final_status": "Ready for Salesforce Update"}
assert api_fields(None, full_row, True) == stored, api_fields(None, full_row, True)

# F: the key exists but the API sent no value
partial = {"company_name": "Adobe", "industry": None}
assert api_fields(partial, None, False)["api_industry"] == "", "F failed"

# G: the key exists but its value is null
body_with_null = {"company_name": "Adobe", "city": None}
result = api_fields(body_with_null, None, False)
print("city:", repr(result["api_city"]))
print("industry:", repr(result["api_industry"]))
assert result["api_city"] == "", "F"

from results_store import classification_field

old = {"api_response_classification": "Successful Match"}

# called now
assert classification_field("No Match", None, False) == {"api_response_classification": "No Match"}
# reused
assert classification_field("", old, True) == {"api_response_classification": "Successful Match"}
# stored row exists, not reused, no call
assert classification_field("", old, False) == {"api_response_classification": ""}

from results_store import row_values

headers = ["request_id", "duplicate_risk", "review_reason"]
row = {"request_id": "REQ-0001", "review_reason": "Check", "duplicate_risk": "High"}
expected = ["REQ-0001","High","Check"]  # your answer to A
assert row_values(row, headers) == expected, row_values(row, headers)

# a renamed header must stop the run
try:
    row_values(row, ["request_id", "duplicate_risk", "Review Reason"])
    raise AssertionError("should have raised")
except KeyError:
    pass

print("Row order checks passed")


tab = [{"request_id": "REQ-0001"}, {"request_id": "REQ-0004"}]

assert target_row(tab, "REQ-0004") == 3   # already there
assert target_row(tab, "REQ-0003") == 4   # new
assert target_row([], "REQ-0001") == 2    # tab has only the header

print("Target row checks passed")

print("All checks passed")