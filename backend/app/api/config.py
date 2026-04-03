from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.config import Config
from app.schemas.config import ConfigCreate, ConfigUpdate, ConfigResponse
from app.utils.auth import get_current_user
from app.models.user import User

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/configs", response_model=list[ConfigResponse])
def get_configs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    configs = db.query(Config).offset(skip).limit(limit).all()
    return configs

@router.post("/configs", response_model=ConfigResponse)
def create_config(config: ConfigCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_config = db.query(Config).filter(Config.key == config.key).first()
    if db_config:
        raise HTTPException(status_code=400, detail="配置键已存在")
    db_config = Config(**config.dict())
    db.add(db_config)
    db.commit()
    db.refresh(db_config)
    return db_config

@router.put("/configs/{config_id}", response_model=ConfigResponse)
def update_config(config_id: int, config: ConfigUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_config = db.query(Config).filter(Config.id == config_id).first()
    if not db_config:
        raise HTTPException(status_code=404, detail="配置不存在")
    update_data = config.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_config, key, value)
    db.commit()
    db.refresh(db_config)
    return db_config

@router.delete("/configs/{config_id}")
def delete_config(config_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_config = db.query(Config).filter(Config.id == config_id).first()
    if not db_config:
        raise HTTPException(status_code=404, detail="配置不存在")
    db.delete(db_config)
    db.commit()
    return {"detail": "配置删除成功"}