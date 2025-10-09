import os
import json
import httpx
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

FEW_SHOT_EXAMPLES_PATH = "examples/few_shot_examples.json"

def load_examples():
    with open(FEW_SHOT_EXAMPLES_PATH, "r") as f:
        return json.load(f)

def generate_sql_json(user_input: str):
    examples = load_examples()
    prompt = f"""
You are a database assistant. Convert the user input to a structured JSON
with keys: action, table, columns, values. Use the examples below for reference:
{json.dumps(examples, indent=2)}

Rules:
- Use only "insert" for adding new data and "select" for reading data.
- Table names must be lowercase (e.g., "employees").
- Respond only with JSON, do not include any extra text.

User Input: {user_input}
"""

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_API_KEY
    }

    data = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.0, "maxOutputTokens": 500}
    }

    with httpx.Client(verify=False, timeout=30) as client:
        response = client.post(GEMINI_API_URL, headers=headers, json=data)

    try:
        result_content = response.json()
        parts = result_content.get("candidates", [{}])[0].get("content")

        # If it's a dict with 'parts'
        if isinstance(parts, dict) and "parts" in parts:
            text_output = parts["parts"][0]["text"]
        # If it's already a string
        else:
            text_output = parts if isinstance(parts, str) else json.dumps(parts)

        # Remove ```json fences if present
        if text_output.startswith("```json"):
            text_output = text_output.split("```json")[1].split("```")[0].strip()

        query_json = json.loads(text_output)

        # Normalize keys
        query_json["action"] = query_json.get("action", "").lower()
        query_json["table"] = query_json.get("table", "").lower()
        query_json["columns"] = query_json.get("columns", [])
        query_json["values"] = query_json.get("values", [])

        return query_json

    except Exception as e:
        return {"error": f"Failed to parse LLM output: {e}"}

