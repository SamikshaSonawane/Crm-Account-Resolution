from response_classifier import classify_response

full = {"company_name": "Acme", "industry": "Software", "country": "India"}

assert classify_response(200, full) == "Successful Match"
assert classify_response(200, {**full, "industry": None}) == "Partial Match"
assert classify_response(200, {**full, "country": ""}) == "Partial Match"
assert classify_response(200, {**full, "company_name": None}) == "No Match"
assert classify_response(200, {"domain": "x.com"}) == "No Match"
assert classify_response(401, None) == "API/Error"
assert classify_response(None, None) == "API/Error"
assert classify_response(200, None) == "API/Error"

print("All checks passed")