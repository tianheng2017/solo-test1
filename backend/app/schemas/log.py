from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class OperationLogResponse(BaseModel):
    id: int
    user_id: Optional[int] = None
    username: Optional[str] = None
    action: str
    resource: Optional[str] = None
    ip: Optional[str] = None
    user_agent: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

class LoginLogResponse(BaseModel):
    id: int
    username: str
    ip: Optional[str] = None
    user_agent: Optional[str] = None
    status: bool
    message: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True