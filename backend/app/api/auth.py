from fastapi import APIRouter, Depends, HTTPException, Form
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.db.models import User, Admin
from app.core import security

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------- 用户注册 ----------------
@router.post("/register")
def register(
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    print(f"开始注册流程: username={username}")

    # 1. 查询数据库是否存在用户
    existing_user = db.query(User).filter(User.username == username).first()
    if existing_user:
        print(f"用户名已存在: {username}")
        raise HTTPException(status_code=400, detail="用户名已存在，请换一个")
    print("用户名不存在，可以注册")

    # 2. 生成密码哈希
    hashed_password = security.get_password_hash(password)
    print(f"生成哈希密码: {hashed_password}")

    # 3. 构建用户对象
    new_user = User(username=username, hashed_password=hashed_password, role="user")
    print("创建 User 对象完成")

    # 4. 添加到数据库
    db.add(new_user)
    print("添加到 session 完成")

    db.commit()
    print("提交数据库成功")

    db.refresh(new_user)
    print(f"刷新数据库对象成功，用户 id={new_user.id}")

    return {"msg": "注册成功"}


# ---------------- 用户登录 ----------------
@router.post("/login/user")
def login_user(
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.username == username).first()
    if not user or not security.verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    
    token = security.create_access_token({"sub": user.username, "role": "user"})
    return {
        "access_token": token,
        "token_type": "bearer",
        "role": "user",
        "user_id": user.id,  # <-- 这里加上 user_id
        "username": user.username
    }


# ---------------- 管理员登录 ----------------
@router.post("/login/admin")
def login_admin(
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    admin = db.query(Admin).filter(Admin.username == username).first()
    if not admin or not security.verify_password(password, admin.hashed_password):
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    
    token = security.create_access_token({"sub": admin.username, "role": "admin"})
    return {"access_token": token, "token_type": "bearer", "role": "admin"}
