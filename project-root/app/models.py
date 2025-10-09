from pydantic import BaseModel
from datetime import date
from typing import Optional

class EmployeeModel(BaseModel):
    name: str
    leave_type: str
    start_date: str  # ISO format
    end_date: str
    reason: Optional[str]

