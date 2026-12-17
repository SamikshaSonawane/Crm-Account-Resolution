from final_status import decide_final_status

# Row 1 prediction:
assert decide_final_status("High", "Successful Match", "None")[0] == "Ready for Salesforce Update"
# Row 2: High confidence, but the domain is already in Salesforce -> review
assert decide_final_status("High", "Successful Match", "High")[0] == "Sales Ops Review Required"
# Medium confidence, but API error -> API/Error
assert decide_final_status("Medium", "API/Error", "Possible")[0] == "API/Error"
# Row 4: None confidence and blank API class -> No Match
assert decide_final_status(None, "", "")[0] == "No Match"
# Row 5: Low confidence, blank API class -> Needs More Information from Sales Rep
assert decide_final_status("Low", "", "")[0] == "Needs More Information from Sales Rep"
# Row 6: High confidence, but API class is Partial Match -> Sales Ops Review Required
assert decide_final_status("High", "Partial Match", "None")[0] == "Sales Ops Review Required"
# Row 7: High confidence, API class is Successful Match, but duplicate risk is blank -> Sales Ops Review Required
assert decide_final_status("High", "Successful Match", "")[0] == "Sales Ops Review Required"
# Row 8: High confidence, API class is No Match, duplicate risk is None -> Sales Ops Review Required
assert decide_final_status("High", "No Match", "None")[0] == "Sales Ops Review Required"
# Row 9: High confidence, API class is blank duplicte risk is High -> Sales Ops Review Required
assert decide_final_status("High", "", "High")[0] == "Sales Ops Review Required"

# Row 10: Acme. Medium AND Possible: the reason must show both problems
status, reason = decide_final_status("Medium", "", "Possible")
assert "not certain" in reason
assert "Possible duplicate" in reason

print("All tests passed!")