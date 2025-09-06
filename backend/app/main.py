from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, chat ,admin, users
from app.db.session import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()


# ✅ CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # 建议写前端地址，不要 *
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 根路由（用于测试）
@app.get("/")
def root():
    return {"msg": "FastAPI is running"}

# 挂载路由
app.include_router(auth.router)
app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(admin.router, prefix="/api")
app.include_router(users.router, prefix="/api")