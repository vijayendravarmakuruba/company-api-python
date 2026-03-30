#used to define tables
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
 
class Company(Base):#create table class
    __tablename__ = "companies"
 
    id = Column(Integer, primary_key=True, index=True)#index for faster search
    name = Column(String(100))
 
    departments = relationship("Department", back_populates="company")
 
 
class Department(Base):
    __tablename__ = "departments"#table name in db
 
    id = Column(Integer, primary_key=True, index=True)
    dept_name = Column(String(50))
    company_id = Column(Integer, ForeignKey("companies.id"))
 
    company = relationship("Company", back_populates="departments")#automatic updation in depart if changes happen in company
    employees = relationship("Employee", back_populates="department")
    projects = relationship("Project", back_populates="department")
 
 
class Employee(Base):
    __tablename__ = "employees"
 
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50))
    department_id = Column(Integer, ForeignKey("departments.id"))
 
    department = relationship("Department", back_populates="employees")
 
 
class Project(Base):
    __tablename__ = "projects"
 
    id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String(100))
    department_id = Column(Integer, ForeignKey("departments.id"))
 
    department = relationship("Department", back_populates="projects")