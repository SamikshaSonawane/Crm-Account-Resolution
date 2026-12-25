from sheet_checks import check_columns

TAB = "Existing_Salesforce_Accounts"
required = ["company_name", "website"]

# Test 1: all columns present. A raise here crashes the script.
check_columns(["company_name", "website"], required, TAB)

# Test 2: "Website" instead of "website" must stop the run
try:
    check_columns(["company_name", "Website"], required, TAB)
    raise AssertionError("should have raised")
except ValueError as e:
    assert TAB in str(e), str(e)
    assert "website" in str(e), str(e)

# Test 3: an extra column is fine
check_columns(["company_name", "website", "extra"], required, TAB)

print("All checks passed")