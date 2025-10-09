# app/validator.py

ALLOWED_ACTIONS = ["insert", "select"]
ALLOWED_TABLES = ["employees"]

# Expected columns for each table
EXPECTED_COLUMNS = {
    "employees": ["employee_name", "start_date", "end_date", "reason"]
}

def validate_query(query_json):
    try:
        action = query_json.get("action", "").lower()
        table = query_json.get("table", "").lower()

        if action not in ALLOWED_ACTIONS:
            return False
        if table not in ALLOWED_TABLES:
            return False

        # Check columns for insert
        if action == "insert" and table in EXPECTED_COLUMNS:
            expected_cols = EXPECTED_COLUMNS[table]
            # Ensure all LLM columns are in expected columns
            for col in query_json.get("columns", []):
                if col not in expected_cols:
                    return False

        return True
    except Exception:
        return False

def fallback_response():
    return {"error": "Query could not be validated. Please check input."}

