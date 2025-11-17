from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Plan(Base):
    __tablename__ = 'plans'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    created_at = Column(String)  # Consider using DateTime for actual timestamps

class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, index=True)
    plan_id = Column(Integer)
    title = Column(String, index=True)
    completed = Column(Integer)  # 0 for False, 1 for True
    due_date = Column(String)  # Consider using DateTime for actual timestamps