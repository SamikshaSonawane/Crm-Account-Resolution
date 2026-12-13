def classify_response(status_code, body):
    # Rule 1: the system failed, so there is nothing to judge
    if status_code != 200 or body is None:
        return "API/Error"

    # Rule 2: no company name -> "No Match"
    if not body.get("company_name"):
        return "No Match"

    # Rule 3: industry OR country missing -> "Partial Match"
    if not body.get("industry") or not body.get("country"):
        return "Partial Match"
    else:
        return "Successful Match"
