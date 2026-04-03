from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base

class Menu(Base):
    __tablename__ = "menus"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    path = Column(String(100))
    component = Column(String(100))
    icon = Column(String(50))
    parent_id = Column(Integer, ForeignKey("menus.id"))
    order = Column(Integer, default=0)
    status = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    children = relationship("Menu", backref="parent", remote_side=[id])