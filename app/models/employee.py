from typing import List, Optional
from pydantic import BaseModel

class Employee(BaseModel):
    id: int
    name: str
    experience_years: int
    skills: List[str]
    location: str
    availability: str
    specialization: str
    projects: List[str]

class EmployeeResponse(BaseModel):
    message: str
    employees: Optional[List[Employee]] = None 
class EmployeeQuery(BaseModel):
    query: str
