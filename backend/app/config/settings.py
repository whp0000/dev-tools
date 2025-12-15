from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # 应用配置
    APP_NAME: str = "whpTools"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # 数据库配置
    DB_HOST: str = "127.0.0.1"
    DB_PORT: int = 3306
    DB_USER: str = "whptools-user"
    DB_PASSWORD: str = "whptools-password"
    DB_NAME: str = "devtools"
    
    # JWT配置
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_DAYS: int = 30
    
    # CORS配置
    CORS_ORIGINS: list = ["*"]
    
    # 邮箱配置
    SMTP_HOST: str = "smtp.163.com"
    SMTP_PORT: int = 465
    SMTP_USERNAME: str = "whping00@163.com"
    SMTP_PASSWORD: str = "HLS43PNuB9fmUF9h"
    SMTP_FROM_EMAIL: str = "whping00@163.com"
    
    # 验证码配置
    VERIFICATION_CODE_EXPIRE_MINUTES: int = 5
    
    @property
    def DATABASE_URL(self) -> str:
        return f"mysql+pymysql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}?charset=utf8mb4"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

# 创建配置实例
settings = Settings()