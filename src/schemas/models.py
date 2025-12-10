from pydantic import BaseModel
from typing import List, Optional

class Model(BaseModel):
    name: str
    description: Optional[str] = None
    version: Optional[str] = None

class ModelResponse(BaseModel):
    models: List[Model]

class StartModelRequest(BaseModel):
    model_name: str

class ToolResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None