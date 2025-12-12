from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from datetime import timedelta

from app.auth.crud import get_user_by_username, create_user
from app.auth.utils import verify_password, create_access_token, verify_token
from app.schemas.schemas import UserCreate, Token, LoginRecordCreate, User as UserSchema
from app.db.database import get_db
from app.config.settings import settings
from app.models.models import LoginRecord

router = APIRouter(prefix="/auth", tags=["auth"])
oauth2_scheme = HTTPBearer()

@router.post("/register", response_model=Token)
def register(user: UserCreate, db: Session = Depends(get_db)):
    # 检查用户名是否已存在
    existing_user = get_user_by_username(db, username=user.username)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )
    
    # 创建新用户
    create_user(db, user=user)
    
    # 创建访问令牌
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/login", response_model=Token)
def login(request: Request, user: UserCreate, db: Session = Depends(get_db)):
    # 获取IP地址和用户代理
    ip_address = request.client.host if request.client else "unknown"
    user_agent = request.headers.get("user-agent", "unknown")
    
    # 查找用户
    db_user = get_user_by_username(db, username=user.username)
    
    # 记录登录尝试
    login_status = "success"
    if not db_user or not verify_password(user.password, db_user.password_hash):
        login_status = "failed"
        # 记录失败的登录尝试
        login_record = LoginRecord(
            user_id=user.username,
            ip_address=ip_address,
            user_agent=user_agent,
            login_status=login_status
        )
        db.add(login_record)
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 记录成功的登录尝试
    login_record = LoginRecord(
        user_id=db_user.username,
        ip_address=ip_address,
        user_agent=user_agent,
        login_status=login_status
    )
    db.add(login_record)
    db.commit()
    
    # 创建访问令牌
    access_token = create_access_token(data={"sub": db_user.username})
    return {"access_token": access_token, "token_type": "bearer"}

# 获取当前用户
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    return verify_token(credentials.credentials, credentials_exception)

# 获取当前用户信息
@router.get("/me", response_model=UserSchema)
def get_me(db: Session = Depends(get_db), current_user: str = Depends(get_current_user)):
    db_user = get_user_by_username(db, username=current_user)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return db_user