from final_status import decide_final_status

# Row 1 prediction:
assert decide_final_status("High", "Successful Match", "None") == "Ready for Salesforce Update"
# Row 2: High confidence, but the domain is already in Salesforce -> review
assert decide_final_status("High", "Successful Match", "High") == "Sales Ops Review Required"
# Medium confidence, but API error -> API/Error
assert decide_final_status("Medium", "API/Error", "Possible") == "API/Error"
# Row 4: None confidence and blank API class -> No Match
assert decide_final_status(None, "", "") == "No Match"
# Row 5: Low confidence, blank API class -> Needs More Information from Sales Rep
assert decide_final_status("Low", "", "") == "Needs More Information from Sales Rep"
# Row 6: High confidence, but API class is Partial Match -> Sales Ops Review Required
assert decide_final_status("High", "Partial Match", "None") == "Sales Ops Review Required"
# Row 7: High confidence, API class is Successful Match, but duplicate risk is blank -> Sales Ops Review Required
assert decide_final_status("High", "Successful Match", "") == "Sales Ops Review Required"
# Row 8: High confidence, API class is No Match, duplicate risk is None -> Sales Ops Review Required
assert decide_final_status("High", "No Match", "None") == "Sales Ops Review Required"

print("All tests passed!")