from pydantic import BaseModel
from typing import List, Optional

class DataItem(BaseModel):
    id: int
    name: str
    value: float

class DataResponse(BaseModel):
    items: List[DataItem]
    total: int

class DataRequest(BaseModel):
    name: str
    value: float
    description: Optional[str] = None