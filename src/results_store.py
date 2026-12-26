
API_FIELDS = ["company_name", "industry", "country",
              "city", "employee_count", "linkedin_url"]

def find_stored_row(rows, request_id):
    for position, row in enumerate(rows):
        if row.get("request_id") == request_id:
            return position + 2, row
    return None, None

def api_fields(body, stored_row, reuse_stored):
    result = {}
    for field in API_FIELDS:
        api_field = f"api_{field}"
        if reuse_stored and stored_row:
            result[api_field] = stored_row.get(api_field,"")
        elif body:
            result[api_field] = body.get(field) or ""
        else:
            result[api_field] = ""  
    return result
