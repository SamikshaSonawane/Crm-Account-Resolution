from duplicate_check import check_all_accounts

# 1. SET UP: one candidate, two Salesforce accounts
candidate = {"company_name": "Microsoft", "domain": "microsoft.com"}
accounts = [
    {"salesforce_id": "A1", "company_name": "Microsoft Corp",
     "website": "microsoft.co.uk"},      # similar name, different domain -> Possible
    {"salesforce_id": "A2", "company_name": "MSFT Holdings",
     "website": "https://www.microsoft.com/about"},   # same domain -> High
]

# 2. RUN: check_all_accounts
results = check_all_accounts(candidate, accounts)

# 3. VERIFY: results
assert results["duplicate_risk"] == "High"
assert results["matched_salesforce_id"] == "A2" 

print("All checks passed")

# Test 2: no account matches
candidate2 = {"company_name": "Adobe", "domain": "adobe.com"}
accounts2 = [{"salesforce_id": "A9", "company_name": "Zoom", "website": "zoom.us"}]
result = check_all_accounts(candidate2, accounts2)
assert result["duplicate_risk"] == "None"
assert result["matched_salesforce_id"] == ""

print("All checks passed for test 2")

# Test 3: candidate is None (never checked).
result = check_all_accounts(None, accounts)
assert result["duplicate_risk"] == ""
assert result["matched_salesforce_id"] == ""    

print("All checks passed for test 3")

# Test 4: empty accounts list must stop the run, not report "clean"
try:
    check_all_accounts(candidate, [])
    raise AssertionError("should have raised")
except ValueError as e:
    assert "no rows" in str(e)

print("All checks passed for test 4")

# Test 5: two Possible accounts. Predict which id comes back.
candidate5 = {"company_name": "Microsoft", "domain": "microsoft.com"}
accounts5 = [
    {"salesforce_id": "B1", "company_name": "Microsoft Corp", "website": "one.com"},
    {"salesforce_id": "B2", "company_name": "Microsoft Inc", "website": "two.com"},
]
result = check_all_accounts(candidate5, accounts5)
assert result["duplicate_risk"] == "Possible"
assert result["matched_salesforce_id"] == "B1"  # first Possible match wins

print("All checks passed for test 5")
