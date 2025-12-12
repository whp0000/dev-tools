from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config.settings import settings
from app.routes import auth_router, work_records_router, tools_router, admin_router
from app.db.database import engine
from app.models import models

# 创建数据库表
models.Base.metadata.create_all(bind=engine)

# 创建FastAPI应用
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(auth_router)
app.include_router(work_records_router)
app.include_router(tools_router)
app.include_router(admin_router)

# 根路由
@app.get("/")
def root():
    return {"message": "Welcome to whpTools API", "version": settings.APP_VERSION}