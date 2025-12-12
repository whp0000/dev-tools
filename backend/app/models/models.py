from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, UniqueConstraint, Boolean
from sqlalchemy.sql import func
from app.db.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    email_verified = Column(Boolean, default=False, nullable=False)
    verification_code = Column(String(255), nullable=True)
    verification_code_created_at = Column(TIMESTAMP(timezone=True), nullable=True)
    password_reset_code = Column(String(255), nullable=True)
    password_reset_code_created_at = Column(TIMESTAMP(timezone=True), nullable=True)
    is_admin = Column(Boolean, default=False, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())

class WorkRecord(Base):
    __tablename__ = "work_records"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, nullable=False, index=True)
    date = Column(String(10), nullable=False, index=True)
    content = Column(Text, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # 添加唯一约束，确保每个用户每天只有一条工作记录
    __table_args__ = (
        UniqueConstraint('user_id', 'date', name='_user_date_uc'),
    )

class ToolUsage(Base):
    __tablename__ = "tool_usage"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, nullable=False, index=True)
    tool_name = Column(String(255), nullable=False, index=True)
    usage_time = Column(TIMESTAMP(timezone=True), server_default=func.now())
    ip_address = Column(String(255), nullable=True)
    user_agent = Column(String(512), nullable=True)

class LoginRecord(Base):
    __tablename__ = "login_records"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, nullable=False, index=True)
    login_time = Column(TIMESTAMP(timezone=True), server_default=func.now())
    ip_address = Column(String(255), nullable=True)
    user_agent = Column(String(512), nullable=True)
    login_status = Column(String(20), nullable=False, default="success")

class RegisterRecord(Base):
    __tablename__ = "register_records"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, nullable=True, index=True)  # 允许为null，例如注册失败的情况
    username = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False)
    register_time = Column(TIMESTAMP(timezone=True), server_default=func.now())
    ip_address = Column(String(255), nullable=True)
    user_agent = Column(String(512), nullable=True)
    register_status = Column(String(20), nullable=False, default="success")