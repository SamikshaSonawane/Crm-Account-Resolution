from name_matching import name_hit_layer

assert name_hit_layer("Adobe", "adobe") == "exact"
assert name_hit_layer("Adobe", "Adobe Inc.") == "suffix"
assert name_hit_layer("Acme", "Acme Health Systems") == "fuzzy"
assert name_hit_layer("Adobe Systems", "Adobe") is None
assert name_hit_layer("Microsft", "Microsoft Corporation") == "fuzzy"
assert name_hit_layer("Apple", "Apple Hospitality REIT") == "fuzzy"
assert name_hit_layer("", "Adobe") is None

print("All checks passed")