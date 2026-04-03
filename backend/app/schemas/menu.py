from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class MenuBase(BaseModel):
    name: str
    path: Optional[str] = None
    component: Optional[str] = None
    icon: Optional[str] = None
    parent_id: Optional[int] = None
    order: int = 0
    status: bool = True

class MenuCreate(MenuBase):
    pass

class MenuUpdate(BaseModel):
    name: Optional[str] = None
    path: Optional[str] = None
    component: Optional[str] = None
    icon: Optional[str] = None
    parent_id: Optional[int] = None
    order: Optional[int] = None
    status: Optional[bool] = None

class MenuResponse(MenuBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    children: Optional[List['MenuResponse']] = []

    class Config:
        from_attributes = True

MenuResponse.model_rebuild()