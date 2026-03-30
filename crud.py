from sqlalchemy.orm import Session
import models, schemas
 
# -------- Company --------
def create_company(db: Session, company: schemas.CompanyCreate):
    new_company = models.Company(**company.dict())#conv json to db
    db.add(new_company)
    db.commit()
    db.refresh(new_company)
    return new_company
 
 
def get_companies(db: Session):
    return db.query(models.Company).all()
 
 
def get_company(db: Session, company_id: int):
    return db.query(models.Company).filter(models.Company.id == company_id).first()
 
 
def update_company(db: Session, company_id: int, company: schemas.CompanyCreate):
    db_company = get_company(db, company_id)
    if not db_company:
        return None
    db_company.name = company.name
    db.commit()
    db.refresh(db_company)
    return db_company
 
 
def delete_company(db: Session, company_id: int):
    db_company = get_company(db, company_id)
    if not db_company:
        return None
    db.delete(db_company)
    db.commit()
    return db_company
 
 
# -------- Department --------
def create_department(db: Session, department: schemas.DepartmentCreate):
    new_department = models.Department(**department.dict())
    db.add(new_department)
    db.commit()
    db.refresh(new_department)
    return new_department
 
 
def get_departments(db: Session):
    return db.query(models.Department).all()
 
 
def get_department(db: Session, department_id: int):
    return db.query(models.Department).filter(models.Department.id == department_id).first()
 
 
def update_department(db: Session, department_id: int, department: schemas.DepartmentCreate):
    db_department = get_department(db, department_id)
    if not db_department:
        return None
    db_department.dept_name = department.dept_name
    db_department.company_id = department.company_id
    db.commit()
    db.refresh(db_department)
    return db_department
 
 
def delete_department(db: Session, department_id: int):
    db_department = get_department(db, department_id)
    if not db_department:
        return None
    db.delete(db_department)
    db.commit()
    return db_department
 
 
#  Employee 
def create_employee(db: Session, emp: schemas.EmployeeCreate):
    new_emp = models.Employee(**emp.dict())
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp
 
 
def get_employees(db: Session):
    return db.query(models.Employee).all()
 
 
def get_employee(db: Session, employee_id: int):
    return db.query(models.Employee).filter(models.Employee.id == employee_id).first()
 
 
def update_employee(db: Session, employee_id: int, emp: schemas.EmployeeCreate):
    db_emp = get_employee(db, employee_id)
    if not db_emp:
        return None
    db_emp.first_name = emp.first_name
    db_emp.department_id = emp.department_id
    db.commit()
    db.refresh(db_emp)
    return db_emp
 
 
def delete_employee(db: Session, employee_id: int):
    db_emp = get_employee(db, employee_id)
    if not db_emp:
        return None
    db.delete(db_emp)
    db.commit()
    return db_emp
 
 
# -------- Project --------
def create_project(db: Session, project: schemas.ProjectCreate):
    new_project = models.Project(**project.dict())
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    return new_project
 
 
def get_projects(db: Session):
    return db.query(models.Project).all()
 
 
def get_project(db: Session, project_id: int):
    return db.query(models.Project).filter(models.Project.id == project_id).first()
 
 
def update_project(db: Session, project_id: int, project: schemas.ProjectCreate):
    db_project = get_project(db, project_id)
    if not db_project:
        return None
    db_project.project_name = project.project_name
    db_project.department_id = project.department_id
    db.commit()
    db.refresh(db_project)
    return db_project
 
 
def delete_project(db: Session, project_id: int):
    db_project = get_project(db, project_id)
    if not db_project:
        return None
    db.delete(db_project)
    db.commit()
    return db_project