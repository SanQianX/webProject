from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.models import Admin
from app.db.session import SessionLocal
from pydantic import BaseModel
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class AdminOut(BaseModel):
    id: int
    username: str
    class Config:
        orm_mode = True

@router.get("/admins", response_model=List[AdminOut])
def get_admins(db: Session = Depends(get_db)):
    return db.query(Admin).all()
