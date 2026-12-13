from name_matching import name_hit_layer, similarity_score
from context_matching import context_state


def find_name_hits(request, candidates):
    """Return every candidate whose name matches, with its signals."""
    hits = []
    for candidate in candidates:
        layer = name_hit_layer(
            request.get("account_name_submitted"),
            candidate.get("company_name"),
        )
        if layer is None:
            continue  # context never creates a candidate
        hits.append({
            "candidate": candidate,
            "layer": layer,
            "industry": context_state(
                request.get("industry_submitted"), candidate.get("industry")
            ),
            "country": context_state(
                request.get("country_submitted"), candidate.get("country")
            ),
        })
    return hits


def build_reason(hit):
    name = hit["candidate"]["company_name"]
    return (f"{name}: {hit['layer']} hit; "
            f"industry {hit['industry']}; country {hit['country']}")

def drop_conflicts(hits):
    clean = []
    for hit in hits:
        if hit["industry"] == "conflict" or hit["country"] == "conflict":
            continue
        clean.append(hit)
    if clean:
        return clean
    return hits

def assign_confidence(hits):
    if len(hits) == 0:
        return None
    if len(hits) >= 2:
        return "Low"
    hit = hits[0]
    if hit["industry"] == "conflict" or hit["country"] == "conflict":
        return "Low"
    if (hit["layer"] in ("exact", "suffix") and
            hit["industry"] == "agree" and hit["country"] == "agree"):
        return "High"
    return "Medium"

def select_candidate(request, candidates):
    hits = find_name_hits(request, candidates)
    left = drop_conflicts(hits)
    confidence = assign_confidence(left)

    selected = None
    if confidence in ("High", "Medium"):
        selected = left[0]["candidate"]

    reason = " | ".join(build_reason(hit) for hit in hits)
    
    score = None
    if selected is not None:
        score = round(similarity_score(
            request.get("account_name_submitted"),
            selected.get("company_name"),
        ), 3)

    return {"candidate": selected, "confidence": confidence,
            "reason": reason, "name_similarity_score": score}