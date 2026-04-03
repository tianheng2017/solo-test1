from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ConfigBase(BaseModel):
    key: str
    value: str
    name: str
    description: Optional[str] = None
    type: str = "string"
    status: bool = True

class ConfigCreate(ConfigBase):
    pass

class ConfigUpdate(BaseModel):
    key: Optional[str] = None
    value: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    type: Optional[str] = None
    status: Optional[bool] = None

class ConfigResponse(ConfigBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True