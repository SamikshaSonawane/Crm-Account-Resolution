from select_candidate import find_name_hits, build_reason
from select_candidate import drop_conflicts
from select_candidate import assign_confidence
from select_candidate import select_candidate

candidates = [
    {"company_name": "Apple Inc", "industry": "Technology", "country": "USA"},
    {"company_name": "Apple Hospitality REIT", "industry": "Real Estate", "country": "USA"},
]
request = {"account_name_submitted": "Apple",
           "industry_submitted": "Technology", "country_submitted": ""}

hits = find_name_hits(request, candidates)
assert len(hits) == 2
assert build_reason(hits[0]) == "Apple Inc: suffix hit; industry agree; country blank"
assert build_reason(hits[1]) == "Apple Hospitality REIT: fuzzy hit; industry conflict; country blank"

# one clean candidate exists: the conflicting one is dropped
left = drop_conflicts(find_name_hits(request, candidates))
assert len(left) == 1
assert left[0]["candidate"]["company_name"] == "Apple Inc"

# every candidate conflicts: nothing is dropped
retail = {"account_name_submitted": "Apple",
          "industry_submitted": "Retail", "country_submitted": ""}
assert len(drop_conflicts(find_name_hits(retail, candidates))) == 2

def run(industry, country, rows=candidates):
    req = {"account_name_submitted": "Apple",
           "industry_submitted": industry, "country_submitted": country}
    return assign_confidence(drop_conflicts(find_name_hits(req, rows)))

assert run("Technology", "") == "Medium"      # A
assert run("", "") == "Low"                   # B
assert run("Retail", "") == "Low"             # C
assert run("Technology", "USA") == "High"     # D
assert run("Real Estate", "USA") == "Medium"  # E
assert run("Retail", "", candidates[:1]) == "Low"  # one bad hit
assert run("", "", []) is None                # no candidates

result = select_candidate(request, candidates)
assert result["candidate"]["company_name"] == "Apple Inc"
assert "REIT" in result["reason"]

result = select_candidate(retail, candidates)
assert result["confidence"] == "Low"
assert result["candidate"] is None

result = select_candidate(request, [])
assert result["confidence"] is None
assert result["reason"] == ""

print("All checks passed")