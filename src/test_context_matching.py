from context_matching import context_state

assert context_state("Software", "software") == "agree"
assert context_state("Software", "") == "blank"
assert context_state("", "") == "blank"  
assert context_state("Healthcare", "Health Care") == "conflict"
assert context_state("Software", "Information Technology") == "conflict"
assert context_state(None, "India") == "blank"



print("All checks passed")