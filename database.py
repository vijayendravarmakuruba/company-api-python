from sqlalchemy import create_engine#fun to connect to database
from sqlalchemy.orm import sessionmaker, declarative_base
 
DATABASE_URL = "sqlite:///./employees.db"
 
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})#allows fast api to access db
 
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)#creates db sessions
 
Base = declarative_base()#base class for models