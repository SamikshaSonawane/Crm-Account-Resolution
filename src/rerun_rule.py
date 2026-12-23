from duplicate_risk import normalize_domain

ANSWERS = ("Successful Match", "Partial Match", "No Match")


def can_reuse(stored_row, domain):
    """True = we already have an answer for this domain, so don't call.

    stored_row: the Enrichment_Results row (a dict) for this request_id,
    or None if there is no row yet.
    """
    # 1. never stored -> we know nothing, so call
    if not stored_row:
        return False

    # 2. the domain changed -> it's a new question, so call
    stored_domain = normalize_domain(stored_row["selected_candidate_domain"])
    if stored_domain != normalize_domain(domain):
        return False

    # 3. reuse only if we got an answer
    return stored_row["api_response_classification"] in ANSWERS