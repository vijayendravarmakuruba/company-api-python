from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import schemas, crud
from database import SessionLocal
 
router = APIRouter()
 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
 
 
@router.post("/", response_model=schemas.EmployeeResponse)
def create(emp: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    return crud.create_employee(db, emp)
 
 
@router.get("/", response_model=list[schemas.EmployeeResponse])
def read_all(db: Session = Depends(get_db)):
    return crud.get_employees(db)
 
 
@router.get("/{employee_id}", response_model=schemas.EmployeeResponse)
def read_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = crud.get_employee(db, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee
 
 
@router.put("/{employee_id}", response_model=schemas.EmployeeResponse)
def update_employee(employee_id: int, emp: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    updated = crud.update_employee(db, employee_id, emp)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found")
    return updated
 
 
@router.delete("/{employee_id}", response_model=schemas.EmployeeResponse)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_employee(db, employee_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Employee not found")
    return deleted