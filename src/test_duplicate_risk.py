from duplicate_risk import account_risk

assert account_risk("adobe.com", "Adobe", "adobe.com", "Adobe") == "High"
assert account_risk("adobe.com", "Adobe", "adobe.com", "Old Name") == "High"
assert account_risk("adobe.com", "Adobe", "", "Adobe Inc") == "Possible"
assert account_risk("adobe.com", "Adobe", "zoom.us", "Zoom") == "None"
assert account_risk("", "Acme Health Systems", "", "Acme") == "Possible"

print("All checks passed")