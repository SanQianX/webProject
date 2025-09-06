from fastapi import APIRouter, Depends, HTTPException, Form, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from app.db.session import SessionLocal
from app.db.models import User, Admin, Message
from app.core import security  # 你现有的哈希/JWT方法（如需鉴权可接入）
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.models import Message
from datetime import datetime
from fastapi import Form
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/chat")
router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ========== 用户：发送消息 ==========
@router.post("/messages/send")
def user_send_message(
    user_id: int = Form(...),
    content: str = Form(...),
    db: Session = Depends(get_db)
):
    # 1) 校验用户存在
    user = db.query(User).get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    # 2) 写入消息，sender=user, status=new
    msg = Message(
        user_id=user.id,
        admin_id=None,
        content=content,
        sender_type="user",
        status="new"
    )
    print(f"user_id={user_id}, content={content}")

    db.add(msg)
    db.commit()
    db.refresh(msg)
    return JSONResponse(
        content={
            "ok": True,
            "id": msg.id,
            "user_id": msg.user_id,
            "admin_id": msg.admin_id,
            "content": msg.content,
            "sender_type": msg.sender_type,
            "status": msg.status,
            "created_at": msg.created_at.isoformat()
        }
    )

# ========== 管理员：收件箱（按用户聚合）==========
@router.get("/admin/inbox")
def get_admin_inbox(db: Session = Depends(get_db)):
    # 获取所有用户有新消息的最后一条消息
    subquery = (
        db.query(
            Message.user_id,
            func.max(Message.created_at).label("last_time")
        )
        .filter(Message.sender_type=="user", Message.status=="new")
        .group_by(Message.user_id)
        .subquery()
    )

    messages = (
        db.query(Message)
        .join(subquery, (Message.user_id == subquery.c.user_id) & (Message.created_at == subquery.c.last_time))
        .all()
    )

    return [
        {
            "user_id": msg.user_id,
            "last_message": msg.content,
            "last_sender": msg.sender_type,
            "last_time": msg.created_at.isoformat()
        }
        for msg in messages
    ]



# ========== 管理员：回复用户 ==========
@router.post("/admin/reply")
def admin_reply(
    admin_id: int = Form(...),
    user_id: int = Form(...),
    content: str = Form(...),
    db: Session = Depends(get_db)
):
    msg = Message(
        user_id=user_id,
        admin_id=admin_id,
        content=content,
        sender_type="admin",
        status="replied"
    )
    db.add(msg)
    # 将用户之前的 "new" 消息状态改为 "read"
    db.query(Message).filter(
        Message.user_id == user_id,
        Message.sender_type == "user",
        Message.status == "new"
    ).update({"status": "read"})
    
    db.commit()
    db.refresh(msg)

    return {
        "ok": True,
        "id": msg.id,
        "user_id": msg.user_id,
        "admin_id": msg.admin_id,
        "content": msg.content,
        "sender_type": msg.sender_type,
        "status": msg.status,
        "created_at": msg.created_at.isoformat()
    }
# ========== 用户：获取与管理员的历史对话 ==========

@router.get("/messages/history")
def get_chat_history(
    user_id: int = Query(...),
    db: Session = Depends(get_db)
):
    # 打印接收的用户ID，方便调试参数是否正确传递
    print(f"获取聊天记录 - 用户ID: {user_id}")
    
    messages = (
        db.query(Message)
        .filter(Message.user_id == user_id)
        .order_by(Message.created_at.asc())
        .all()
    )
    
    # 打印查询到的消息数量
    print(f"查询到的消息总数: {len(messages)}")
    
    # 如果有消息，打印第一条和最后一条的时间，确认排序是否正确
    if messages:
        print(f"最早消息时间: {messages[0].created_at}")
        print(f"最新消息时间: {messages[-1].created_at}")
    
    result = [
        {
            "id": msg.id,
            "user_id": msg.user_id,
            "admin_id": msg.admin_id,
            "content": msg.content,
            "sender_type": msg.sender_type,
            "status": msg.status,
            "created_at": msg.created_at.isoformat()
        }
        for msg in messages
    ]
    
    return result
