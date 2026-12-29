def candidate_fields(result):
    candidate = result["candidate"] or {}
    score = result["name_similarity_score"]
    return {
        "selected_candidate_id": candidate.get("candidate_id", ""),
        "selected_candidate_name": candidate.get("company_name", ""),
        "selected_candidate_domain": candidate.get("domain", ""),
        "candidate_match_confidence": result["confidence"] or "",
        "name_similarity_score": "" if score is None else score,
    }

def outcome_fields(risk, status, reason, skip_note):
    review_reason = reason
    # your rule: if there is a skip note, add " | " and the note
    if skip_note :
        review_reason = reason + " | " + skip_note
    return {
        "review_reason": review_reason,
        "duplicate_risk": risk["duplicate_risk"],
        "duplicate_risk_reason": risk["duplicate_risk_reason"],
        "matched_salesforce_id": risk["matched_salesforce_id"],
        "final_status": status
    }