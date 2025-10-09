from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("MONGODB_DB", "leave_management")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# Ensure collection exists
db.employees.insert_one({
    "name": "Test User",
    "leave_type": "casual",
    "start_date": "2025-01-01",
    "end_date": "2025-01-02",
    "reason": "Initial data"
})

print("MongoDB initialized with sample data.")
