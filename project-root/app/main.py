from fastapi import FastAPI
from app.db import db  # your async Mongo connection
from app.llm_agent import generate_sql_json
from app.validator import validate_query
from datetime import datetime
from app.schemas import QueryRequest

app = FastAPI(title="Natural Language Leave Management (MongoDB)")

@app.post("/process_query/")
async def process_query(request: QueryRequest):
    user_query = request.query
    query_json = generate_sql_json(user_query)

    # DEBUG: print what the LLM returned
    print("LLM Output:", query_json)

    if "error" in query_json or not validate_query(query_json):
        return {"error": "Query could not be validated. Please check input."}

    action = query_json.get("action")
    table = query_json.get("table")
    columns = query_json.get("columns", [])
    values = query_json.get("values", [])

    if action == "insert" and table == "employees":
        doc = dict(zip(columns, values))
        for key in ["start_date", "end_date"]:
            if key in doc and doc[key]:
                doc[key] = datetime.fromisoformat(doc[key])
        result = await db.employees.insert_one(doc)
        doc["_id"] = str(result.inserted_id)
        return {"status": "success", "data": doc}

    if action == "select" and table == "employees":
        cursor = db.employees.find()
        data = []
        async for doc in cursor:
            doc["_id"] = str(doc["_id"])
            data.append(doc)
        return {"status": "success", "data": data}

    return {"error": "Action not supported yet"}

