from fastapi import FastAPI
from database import engine, Base
from routers import employee, company, department, project
 
Base.metadata.create_all(bind=engine)
 
app = FastAPI()
 
app.include_router(employee.router, prefix="/employees", tags=["Employees"])
app.include_router(company.router, prefix="/companies", tags=["Companies"])
app.include_router(department.router, prefix="/departments", tags=["Departments"])
app.include_router(project.router, prefix="/projects", tags=["Projects"])