from pydantic import BaseModel
from typing import List, Optional

class PlanBase(BaseModel):
    name: str
    description: Optional[str] = None

class PlanCreate(PlanBase):
    pass

class Plan(PlanBase):
    id: int

    class Config:
        orm_mode = True

class PlanList(BaseModel):
    plans: List[Plan]