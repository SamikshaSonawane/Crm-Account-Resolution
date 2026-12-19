from enrich import enrich


def fake_must_not_run(domain):
    raise AssertionError(f"fetch was called for {domain}, but this case must skip the call")


def fake_success(domain):
    return 200, {"company_name": "X", "industry": "Y", "country": "Z"}, ""


def fake_timeout(domain):
    return None, None, "Timeout"


adobe = {"company_name": "Adobe Inc", "domain": "adobe.com"}

# Test 1: High duplicate risk. The call must be skipped.
api_class, body, note = enrich(adobe, "High", fetch=fake_must_not_run)
assert api_class == ""
assert body is None
assert note == "API skipped: domain already in Salesforce"

# Test 2: no candidate. The call must be skipped, and the note stays blank.
api_class, body, note = enrich(None, "", fetch=fake_must_not_run)
assert api_class == ""
assert body is None
assert note == ""

# Test 3: Possible risk still calls. Full response gives Successful Match.
api_class, body, note = enrich(adobe, "Possible", fetch=fake_success)
assert api_class == "Successful Match"
assert body["company_name"] == "X"
assert note == ""

# Test 4: failed call becomes API/Error and does not crash.
api_class, body, note = enrich(adobe, "None", fetch=fake_timeout)
assert api_class == "API/Error"
assert body is None

# Test 5: blank domain. No credit is spent.
no_domain = {"company_name": "Adobe Inc", "domain": ""}
api_class, body, note = enrich(no_domain, "None", fetch=fake_must_not_run)
assert api_class == ""
assert note == "API skipped: candidate has no domain"

print("All checks passed")