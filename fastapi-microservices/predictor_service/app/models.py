from pydantic import BaseModel

class PredictionRequest(BaseModel):
    input_data: list

class PredictionResponse(BaseModel):
    prediction: float
    confidence: float

class ModelMetadata(BaseModel):
    model_name: str
    version: str
    description: str