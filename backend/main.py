from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from app.database import engine, Base
from app.api import user, role, menu, log, config

load_dotenv()

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=os.getenv("APP_NAME"),
    version=os.getenv("APP_VERSION")
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(user.router, prefix="/api", tags=["user"])
app.include_router(role.router, prefix="/api", tags=["role"])
app.include_router(menu.router, prefix="/api", tags=["menu"])
app.include_router(log.router, prefix="/api", tags=["log"])
app.include_router(config.router, prefix="/api", tags=["config"])

@app.get("/")
def read_root():
    return {"message": "Backend Management System API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)