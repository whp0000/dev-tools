from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.auth.crud import get_user_by_username, get_all_users
from app.auth.utils import verify_token
from app.db.database import get_db
from app.models.models import User, LoginRecord, ToolUsage, RegisterRecord
from app.schemas.schemas import User as UserSchema, LoginRecord as LoginRecordSchema, ToolUsage as ToolUsageSchema, RegisterRecord as RegisterRecordSchema

router = APIRouter(prefix="/admin", tags=["admin"])
oauth2_scheme = HTTPBearer()

# 获取当前用户
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    username = verify_token(credentials.credentials, credentials_exception)
    user = get_user_by_username(db, username=username)
    if user is None:
        raise credentials_exception
    return user

# 验证管理员权限
async def get_current_admin(current_user: User = Depends(get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    return current_user

# 获取所有用户
@router.get("/users", response_model=list[UserSchema])
async def get_users(
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    return get_all_users(db)

# 获取所有登录记录
@router.get("/login-records", response_model=list[LoginRecordSchema])
async def get_login_records(
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    return db.query(LoginRecord).order_by(desc(LoginRecord.login_time)).offset(skip).limit(limit).all()

# 获取所有工具使用记录
@router.get("/tool-usage", response_model=list[ToolUsageSchema])
async def get_tool_usage(
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    return db.query(ToolUsage).order_by(desc(ToolUsage.usage_time)).offset(skip).limit(limit).all()

# 获取特定用户的登录记录
@router.get("/users/{username}/login-records", response_model=list[LoginRecordSchema])
async def get_user_login_records(
    username: str,
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    # 先根据用户名查询用户
    user = get_user_by_username(db, username=username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    # 使用用户ID过滤登录记录
    return db.query(LoginRecord).filter(LoginRecord.user_id == user.id).order_by(desc(LoginRecord.login_time)).offset(skip).limit(limit).all()

# 获取特定用户的工具使用记录
@router.get("/users/{username}/tool-usage", response_model=list[ToolUsageSchema])
async def get_user_tool_usage(
    username: str,
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    # 先根据用户名查询用户
    user = get_user_by_username(db, username=username)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    # 使用用户ID过滤工具使用记录
    return db.query(ToolUsage).filter(ToolUsage.user_id == user.id).order_by(desc(ToolUsage.usage_time)).offset(skip).limit(limit).all()

# 获取特定工具的使用记录
@router.get("/tools/{tool_name}/usage", response_model=list[ToolUsageSchema])
async def get_tool_specific_usage(
    tool_name: str,
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    return db.query(ToolUsage).filter(ToolUsage.tool_name == tool_name).order_by(desc(ToolUsage.usage_time)).offset(skip).limit(limit).all()

# 获取所有注册记录
@router.get("/register-records", response_model=list[RegisterRecordSchema])
async def get_register_records(
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    return db.query(RegisterRecord).order_by(desc(RegisterRecord.register_time)).offset(skip).limit(limit).all()

# 根据用户名获取注册记录
@router.get("/users/{username}/register-records", response_model=list[RegisterRecordSchema])
async def get_user_register_records(
    username: str,
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    return db.query(RegisterRecord).filter(RegisterRecord.username == username).order_by(desc(RegisterRecord.register_time)).offset(skip).limit(limit).all()

# 根据邮箱获取注册记录
@router.get("/emails/{email}/register-records", response_model=list[RegisterRecordSchema])
async def get_email_register_records(
    email: str,
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    return db.query(RegisterRecord).filter(RegisterRecord.email == email).order_by(desc(RegisterRecord.register_time)).offset(skip).limit(limit).all()
