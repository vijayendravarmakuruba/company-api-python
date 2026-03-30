#organize api codes in separate file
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
 
 
@router.post("/", response_model=schemas.CompanyResponse)
def create(company: schemas.CompanyCreate, db: Session = Depends(get_db)):
    return crud.create_company(db, company)
 
 
@router.get("/", response_model=list[schemas.CompanyResponse])
def read_all(db: Session = Depends(get_db)):
    return crud.get_companies(db)
 
 
@router.get("/{company_id}", response_model=schemas.CompanyResponse)
def read_company(company_id: int, db: Session = Depends(get_db)):
    company = crud.get_company(db, company_id)
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company
 
 
@router.put("/{company_id}", response_model=schemas.CompanyResponse)
def update_company(company_id: int, company: schemas.CompanyCreate, db: Session = Depends(get_db)):
    updated = crud.update_company(db, company_id, company)
    if not updated:
        raise HTTPException(status_code=404, detail="Company not found")
    return updated
 
 
@router.delete("/{company_id}", response_model=schemas.CompanyResponse)
def delete_company(company_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_company(db, company_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Company not found")
    return deleted
