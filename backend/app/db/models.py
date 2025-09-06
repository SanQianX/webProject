from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.db.session import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False, default="user")

class Admin(Base):
    __tablename__ = "admins"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)

class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True, nullable=False)
    admin_id = Column(Integer, ForeignKey("admins.id"), index=True, nullable=True)
    content = Column(Text, nullable=False)
    sender_type = Column(String(10), nullable=False)  # 'user' | 'admin'
    status = Column(String(10), nullable=False, default="new")  # 'new'|'replied'|'read'
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
