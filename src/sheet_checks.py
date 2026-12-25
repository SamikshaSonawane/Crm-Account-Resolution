def check_columns(headers,required,tab_name):
    """Stop early if a required column is missing or misspelled."""
    missing = [col for col in required if col not in headers]
    if missing:
        raise ValueError(f"{tab_name} is missing columns: {missing}")