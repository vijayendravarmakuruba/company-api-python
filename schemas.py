#validate api input/output
from pydantic import BaseModel
from typing import List
 
class CompanyCreate(BaseModel):
    name: str#input json
 
 
class CompanyResponse(BaseModel):
    id: int
    name: str
    departments: List["DepartmentResponse"] = []#output fields
 
    class Config:
        orm_mode = True #return Object instances
 
 
class DepartmentCreate(BaseModel):
    dept_name: str
    company_id: int
 
 
class DepartmentResponse(BaseModel):
    id: int
    dept_name: str
    company_id: int
    employees: List["EmployeeResponse"] = []
    projects: List["ProjectResponse"] = []
 
    class Config:
        orm_mode = True
 
 
class EmployeeCreate(BaseModel):
    first_name: str
    department_id: int
 
 
class EmployeeResponse(BaseModel):
    id: int
    first_name: str
    department_id: int
 
    class Config:
        orm_mode = True
 
 
class ProjectCreate(BaseModel):
    project_name: str
    department_id: int
 
 
class ProjectResponse(BaseModel):
    id: int
    project_name: str
    department_id: int
 
    class Config:
        orm_mode = True