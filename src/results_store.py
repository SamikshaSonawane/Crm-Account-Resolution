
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

def classification_field(api_class, stored_row, reuse_stored):
    # 1. reused and there is a stored row -> take the stored value
    if reuse_stored and stored_row:
        return {"api_response_classification": stored_row.get("api_response_classification", "")}

    # 2. otherwise -> use api_class (it is already "" if we never called)
    return {"api_response_classification":api_class}

def row_values(row, headers):
    values = []
    for header in headers:
        values.append(row[header])
    return values

def target_row(rows, request_id):
    sheet_row, _ = find_stored_row(rows,request_id)
    if sheet_row:
        return sheet_row
    else:
        return len(rows)+2