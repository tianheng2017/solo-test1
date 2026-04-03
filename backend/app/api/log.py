from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.log import OperationLog, LoginLog
from app.schemas.log import OperationLogResponse, LoginLogResponse
from app.utils.auth import get_current_user
from app.models.user import User

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/operation-logs", response_model=list[OperationLogResponse])
def get_operation_logs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    logs = db.query(OperationLog).offset(skip).limit(limit).all()
    return logs

@router.get("/login-logs", response_model=list[LoginLogResponse])
def get_login_logs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    logs = db.query(LoginLog).offset(skip).limit(limit).all()
    return logs