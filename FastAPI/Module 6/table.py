from database import Base
from sqlalchemy import Column, Integer, String, Boolean

class Todos(Base):
    __tablename__ = 'todos'
    
    id = Column(Integer, primary_key = True, index = True) # ekhane nij theke id nibe user er ta nibe na tai index use kora
    title = Column(String)
    description = Column(String)
    priority = Column(Integer)
    completed = Column(Boolean, default = False)