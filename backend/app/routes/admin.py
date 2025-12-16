from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import Optional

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
@router.get("/users")
async def get_users(
    username: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    # 根据用户名过滤
    if username:
        users = db.query(User).filter(User.username.contains(username)).offset(skip).limit(limit).all()
        total_count = db.query(User).filter(User.username.contains(username)).count()
    else:
        users = get_all_users(db).offset(skip).limit(limit).all()
        total_count = db.query(User).count()
    
    # 转换为字典列表
    result = []
    for user in users:
        user_dict = user.__dict__.copy()
        # 移除SQLAlchemy内部属性
        user_dict.pop("_sa_instance_state", None)
        result.append(user_dict)
    
    # 返回包含数据和总记录数的对象
    return {"items": result, "total": total_count}

# 获取所有登录记录
@router.get("/login-records")
async def get_login_records(
    username: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    # 关联查询获取用户名
    query = db.query(LoginRecord, User.username).outerjoin(User, LoginRecord.user_id == User.id)
    
    # 支持按用户名筛选
    if username:
        query = query.filter(User.username.contains(username))
    
    # 获取总记录数
    total_count = query.count()
    
    # 获取当前页数据
    records = query.order_by(desc(LoginRecord.login_time)).offset(skip).limit(limit).all()
    
    # 转换为字典列表，将user_id替换为username
    result = []
    for record, username in records:
        record_dict = record.__dict__.copy()
        # 移除SQLAlchemy内部属性
        record_dict.pop("_sa_instance_state", None)
        # 添加username字段，替换user_id
        record_dict["username"] = username or "未知用户"  # 登录失败时可能没有用户
        del record_dict["user_id"]
        result.append(record_dict)
    
    # 返回包含数据和总记录数的对象
    return {"items": result, "total": total_count}

# 获取所有工具使用记录
@router.get("/tool-usage")
async def get_tool_usage(
    skip: int = 0,
    limit: int = 100,
    username: Optional[str] = None,
    tool_name: Optional[str] = None,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    query = db.query(ToolUsage, User.username).outerjoin(User, ToolUsage.user_id == User.id)
    
    # 支持按用户名和工具名筛选
    if username:
        query = query.filter(User.username == username)
    if tool_name:
        query = query.filter(ToolUsage.tool_name == tool_name)
    
    # 获取总记录数
    total_count = query.count()
    
    # 获取当前页数据
    records = query.order_by(desc(ToolUsage.usage_time)).offset(skip).limit(limit).all()
    
    # 转换为字典列表，将user_id替换为username
    result = []
    for record, username in records:
        record_dict = record.__dict__.copy()
        # 移除SQLAlchemy内部属性
        record_dict.pop("_sa_instance_state", None)
        # 添加username字段，替换user_id
        record_dict["username"] = username or "未知用户"
        del record_dict["user_id"]
        result.append(record_dict)
    
    # 返回包含数据和总记录数的对象
    return {"items": result, "total": total_count}

# 获取特定用户的登录记录
@router.get("/users/{username}/login-records")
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
    query = db.query(LoginRecord).filter(LoginRecord.user_id == user.id)
    
    # 获取总记录数
    total_count = query.count()
    
    # 获取当前页数据
    records = query.order_by(desc(LoginRecord.login_time)).offset(skip).limit(limit).all()
    
    # 转换为字典列表，将user_id替换为username
    result = []
    for record in records:
        record_dict = record.__dict__.copy()
        # 移除SQLAlchemy内部属性
        record_dict.pop("_sa_instance_state", None)
        # 添加username字段，替换user_id
        record_dict["username"] = username
        del record_dict["user_id"]
        result.append(record_dict)
    
    # 返回包含数据和总记录数的对象
    return {"items": result, "total": total_count}

# 获取特定用户的工具使用记录
@router.get("/users/{username}/tool-usage")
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
    query = db.query(ToolUsage).filter(ToolUsage.user_id == user.id)
    
    # 获取总记录数
    total_count = query.count()
    
    # 获取当前页数据
    records = query.order_by(desc(ToolUsage.usage_time)).offset(skip).limit(limit).all()
    
    # 转换为字典列表，将user_id替换为username
    result = []
    for record in records:
        record_dict = record.__dict__.copy()
        # 移除SQLAlchemy内部属性
        record_dict.pop("_sa_instance_state", None)
        # 添加username字段，替换user_id
        record_dict["username"] = username
        del record_dict["user_id"]
        result.append(record_dict)
    
    # 返回包含数据和总记录数的对象
    return {"items": result, "total": total_count}

# 获取特定工具的使用记录
@router.get("/tools/{tool_name}/usage")
async def get_tool_specific_usage(
    tool_name: str,
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    # 关联查询获取用户名
    query = db.query(ToolUsage, User.username).outerjoin(User, ToolUsage.user_id == User.id).filter(ToolUsage.tool_name == tool_name)
    
    # 获取总记录数
    total_count = query.count()
    
    # 获取当前页数据
    records = query.order_by(desc(ToolUsage.usage_time)).offset(skip).limit(limit).all()
    
    # 转换为字典列表，将user_id替换为username
    result = []
    for record, username in records:
        record_dict = record.__dict__.copy()
        # 移除SQLAlchemy内部属性
        record_dict.pop("_sa_instance_state", None)
        # 添加username字段，替换user_id
        record_dict["username"] = username or "未知用户"
        del record_dict["user_id"]
        result.append(record_dict)
    
    # 返回包含数据和总记录数的对象
    return {"items": result, "total": total_count}

# 获取所有注册记录
@router.get("/register-records")
async def get_register_records(
    username: Optional[str] = None,
    email: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    query = db.query(RegisterRecord)
    
    # 支持按用户名和邮箱筛选
    if username:
        query = query.filter(RegisterRecord.username.contains(username))
    if email:
        query = query.filter(RegisterRecord.email.contains(email))
    
    # 获取总记录数
    total_count = query.count()
    
    # 获取当前页数据
    records = query.order_by(desc(RegisterRecord.register_time)).offset(skip).limit(limit).all()
    
    # 转换为字典列表
    result = []
    for record in records:
        record_dict = record.__dict__.copy()
        # 移除SQLAlchemy内部属性
        record_dict.pop("_sa_instance_state", None)
        result.append(record_dict)
    
    # 返回包含数据和总记录数的对象
    return {"items": result, "total": total_count}

# 根据用户名获取注册记录
@router.get("/users/{username}/register-records")
async def get_user_register_records(
    username: str,
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    # 使用用户名过滤注册记录
    query = db.query(RegisterRecord).filter(RegisterRecord.username == username)
    
    # 获取总记录数
    total_count = query.count()
    
    # 获取当前页数据
    records = query.order_by(desc(RegisterRecord.register_time)).offset(skip).limit(limit).all()
    
    # 转换为字典列表
    result = []
    for record in records:
        record_dict = record.__dict__.copy()
        # 移除SQLAlchemy内部属性
        record_dict.pop("_sa_instance_state", None)
        result.append(record_dict)
    
    # 返回包含数据和总记录数的对象
    return {"items": result, "total": total_count}

# 根据邮箱获取注册记录
@router.get("/emails/{email}/register-records")
async def get_email_register_records(
    email: str,
    skip: int = 0,
    limit: int = 100,
    current_admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    # 使用邮箱过滤注册记录
    query = db.query(RegisterRecord).filter(RegisterRecord.email == email)
    
    # 获取总记录数
    total_count = query.count()
    
    # 获取当前页数据
    records = query.order_by(desc(RegisterRecord.register_time)).offset(skip).limit(limit).all()
    
    # 转换为字典列表
    result = []
    for record in records:
        record_dict = record.__dict__.copy()
        # 移除SQLAlchemy内部属性
        record_dict.pop("_sa_instance_state", None)
        result.append(record_dict)
    
    # 返回包含数据和总记录数的对象
    return {"items": result, "total": total_count}
