from pydantic import BaseModel
from typing import List, Optional

class PredictionRequest(BaseModel):
    features: List[float]

class PredictionResponse(BaseModel):
    prediction: float
    confidence: Optional[float] = None

class ModelInfoResponse(BaseModel):
    model_name: str
    version: str
    description: str