from enrich import CappedFetch, CallCapReached

def fake(domain):
    return 200, {}, ""

gate = CappedFetch(fake, 2)
gate("adobe.com")
gate ("microsoft.com")

assert gate.calls == 2

try:
    gate("google.com")
    raise AssertionError("CallCapReached should have been raised")
except CallCapReached:
    pass

assert gate.calls == 2

print("All tests passed!")