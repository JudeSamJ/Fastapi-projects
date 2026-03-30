from pydantic import BaseModel,Field
from typing import Optional

class EmployeesCreate(BaseModel):
    name : str = Field(...,max_length=100)
    age : int
    department : Optional[str] = Field(None,max_length=100)

