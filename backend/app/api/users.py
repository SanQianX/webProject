# app/api/users.py
from fastapi import APIRouter, HTTPException, Form, Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.models import User
from app.core import security
from typing import List
from pydantic import BaseModel

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register")
def register(username: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.username == username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="用户名已存在，请换一个")
    
    hashed_password = security.get_password_hash(password)
    user = User(username=username, hashed_password=hashed_password, role="user")
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"msg": "注册成功"}

class UserOut(BaseModel):
    id: int
    username: str

    class Config:
        orm_mode = True

# 获取用户列表
@router.get("/users", response_model=List[UserOut])
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()


