from rerun_rule import can_reuse

row = {"selected_candidate_domain": "adobe.com",
       "api_response_classification": "Successful Match"}

# 1. no stored row -> call
assert can_reuse(None, "adobe.com") == False, "case 1: no stored row"

# 2. same domain, answered -> reuse
assert can_reuse(row, "adobe.com") == True, "case 2: successful match"

# 3. No Match is still an answer -> reuse
no_match = {**row, "api_response_classification": "No Match"}
assert can_reuse(no_match, "adobe.com") == True, "case 3: no match"

# 4. error = no answer -> call
error = {**row, "api_response_classification": "API/Error"}
assert can_reuse(error, "adobe.com") == False, "case 4: API error"

# 5. blank = never called -> call
blank = {**row, "api_response_classification": ""}
assert can_reuse(blank, "adobe.com") == False, "case 5: blank"

# 6. domain changed -> call
assert can_reuse(row, "adobe.in") == False, "case 6: domain changed"

# 7. same domain written differently -> reuse
www = {**row, "selected_candidate_domain": "www.adobe.com"}
assert can_reuse(www, "adobe.com") == True, "case 7: www prefix"

print("All checks passed")