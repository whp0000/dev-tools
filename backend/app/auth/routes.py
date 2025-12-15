from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from datetime import timedelta, datetime

from app.auth.crud import get_user_by_username, create_user, get_user_by_email, update_user_verification_code, verify_user_email, update_password_reset_code, update_user_password
from app.auth.utils import verify_password, create_access_token, verify_token
from app.auth.email_utils import generate_verification_code, send_verification_email, is_code_expired
from app.schemas.schemas import (
    UserCreate, Token, LoginRecordCreate, User as UserSchema,
    VerificationCodeRequest, VerificationCodeVerify, EmailLogin, PasswordLogin, PasswordResetRequest, PasswordReset
)
from app.db.database import get_db
from app.config.settings import settings
from app.models.models import LoginRecord, User, RegisterRecord

router = APIRouter(prefix="/auth", tags=["auth"])
oauth2_scheme = HTTPBearer()

@router.post("/register/send-code")
def register_send_code(user: UserCreate, db: Session = Depends(get_db)):
    # 检查密码是否一致
    if user.password != user.confirm_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Passwords do not match"
        )
    
    # 检查用户名是否已存在
    existing_user = get_user_by_username(db, username=user.username)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )
    
    # 检查邮箱是否已存在
    existing_email = get_user_by_email(db, email=user.email)
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # 生成并发送验证码
    verification_code = generate_verification_code()
    
    # 临时存储验证信息到Redis或其他缓存中，这里简化处理，使用内存缓存
    # 注意：实际生产环境应该使用Redis等持久化缓存
    from app.auth import verification_cache
    verification_cache[f"register:{user.email}"] = {
        "username": user.username,
        "password": user.password,
        "code": verification_code,
        "created_at": datetime.now()
    }
    
    send_verification_email(user.email, verification_code, "注册验证")
    
    return {"detail": "Verification code sent successfully."}

@router.post("/register/verify")
def register_verify(request: Request, verify_request: VerificationCodeVerify, db: Session = Depends(get_db)):
    from app.auth import verification_cache
    
    # 获取IP地址和用户代理
    ip_address = request.client.host if request.client else "unknown"
    user_agent = request.headers.get("user-agent", "unknown")
    
    # 检查缓存中的验证信息
    cache_key = f"register:{verify_request.email}"
    if cache_key not in verification_cache:
        # 记录注册失败
        register_record = RegisterRecord(
            username="",
            email=verify_request.email,
            ip_address=ip_address,
            user_agent=user_agent,
            register_status="failed"
        )
        db.add(register_record)
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Verification code not found or expired"
        )
    
    verify_data = verification_cache[cache_key]
    
    # 检查验证码是否过期
    if is_code_expired(verify_data["created_at"]):
        del verification_cache[cache_key]
        # 记录注册失败
        register_record = RegisterRecord(
            username=verify_data["username"],
            email=verify_request.email,
            ip_address=ip_address,
            user_agent=user_agent,
            register_status="failed"
        )
        db.add(register_record)
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Verification code expired"
        )
    
    # 检查验证码是否正确
    if verify_data["code"] != verify_request.code:
        # 记录注册失败
        register_record = RegisterRecord(
            username=verify_data["username"],
            email=verify_request.email,
            ip_address=ip_address,
            user_agent=user_agent,
            register_status="failed"
        )
        db.add(register_record)
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid verification code"
        )
    
    # 创建新用户，直接使用参数构造用户对象
    # 因为在register_send_code中已经验证了密码一致性
    db_user = create_user(db, user=UserCreate(
        username=verify_data["username"],
        email=verify_request.email,
        password=verify_data["password"],
        confirm_password=verify_data["password"]  # 再次使用相同密码，因为已经验证过
    ))
    
    # 验证邮箱
    verify_user_email(db, db_user.id)
    
    # 记录注册成功
    register_record = RegisterRecord(
        user_id=db_user.id,
        username=db_user.username,
        email=db_user.email,
        ip_address=ip_address,
        user_agent=user_agent,
        register_status="success"
    )
    db.add(register_record)
    db.commit()
    
    # 清除缓存
    del verification_cache[cache_key]
    
    # 创建访问令牌
    access_token = create_access_token(data={"sub": db_user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/send-verification-code")
def send_verification_code(request: VerificationCodeRequest, db: Session = Depends(get_db)):
    # 查找用户
    db_user = get_user_by_email(db, email=request.email)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # 生成并发送验证码
    verification_code = generate_verification_code()
    update_user_verification_code(db, db_user.id, verification_code)
    send_verification_email(db_user.email, verification_code, "验证码")
    
    return {"detail": "Verification code sent successfully."}

@router.post("/verify-email")
def verify_email(request: VerificationCodeVerify, db: Session = Depends(get_db)):
    # 查找用户
    db_user = get_user_by_email(db, email=request.email)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # 检查验证码是否有效
    if not db_user.verification_code or db_user.verification_code != request.code:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid verification code"
        )
    
    # 检查验证码是否过期
    if not db_user.verification_code_created_at or is_code_expired(db_user.verification_code_created_at):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Verification code expired"
        )
    
    # 验证邮箱
    verify_user_email(db, db_user.id)
    
    # 创建访问令牌
    access_token = create_access_token(data={"sub": db_user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/login", response_model=Token)
def login(request: Request, user: PasswordLogin, db: Session = Depends(get_db)):
    # 获取IP地址和用户代理
    ip_address = request.client.host if request.client else "unknown"
    user_agent = request.headers.get("user-agent", "unknown")
    
    # 查找用户 - 支持用户名或邮箱
    import re
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if re.match(email_pattern, user.username):
        # 如果是邮箱格式，通过邮箱查找用户
        db_user = get_user_by_email(db, email=user.username)
    else:
        # 否则通过用户名查找用户
        db_user = get_user_by_username(db, username=user.username)
    
    # 记录登录尝试
    login_status = "success"
    if not db_user or not verify_password(user.password, db_user.password_hash):
        login_status = "failed"
        # 记录失败的登录尝试
        # 失败时使用0作为user_id或其他标识符
        login_record = LoginRecord(
            user_id=0,
            ip_address=ip_address,
            user_agent=user_agent,
            login_status=login_status
        )
        db.add(login_record)
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username/email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 记录成功的登录尝试
    login_record = LoginRecord(
        user_id=db_user.id,
        ip_address=ip_address,
        user_agent=user_agent,
        login_status=login_status
    )
    db.add(login_record)
    db.commit()
    
    # 创建访问令牌
    access_token = create_access_token(data={"sub": db_user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/login/email", response_model=Token)
def login_with_email(request: Request, user: EmailLogin, db: Session = Depends(get_db)):
    # 获取IP地址和用户代理
    ip_address = request.client.host if request.client else "unknown"
    user_agent = request.headers.get("user-agent", "unknown")
    
    # 查找用户
    db_user = get_user_by_email(db, email=user.email)
    
    # 记录登录尝试
    login_status = "success"
    if not db_user:
        login_status = "failed"
        # 记录失败的登录尝试
        # 失败时使用0作为user_id或其他标识符
        login_record = LoginRecord(
            user_id=0,
            ip_address=ip_address,
            user_agent=user_agent,
            login_status=login_status
        )
        db.add(login_record)
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 检查验证码是否有效
    if not db_user.verification_code or db_user.verification_code != user.code:
        login_status = "failed"
        # 记录失败的登录尝试
        login_record = LoginRecord(
            user_id=db_user.id,
            ip_address=ip_address,
            user_agent=user_agent,
            login_status=login_status
        )
        db.add(login_record)
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid verification code",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 检查验证码是否过期
    if not db_user.verification_code_created_at or is_code_expired(db_user.verification_code_created_at):
        login_status = "failed"
        # 记录失败的登录尝试
        login_record = LoginRecord(
            user_id=db_user.id,
            ip_address=ip_address,
            user_agent=user_agent,
            login_status=login_status
        )
        db.add(login_record)
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Verification code expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 记录成功的登录尝试
    login_record = LoginRecord(
        user_id=db_user.id,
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
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    username = verify_token(credentials.credentials, credentials_exception)
    db_user = get_user_by_username(db, username=username)
    if not db_user:
        raise credentials_exception
    return db_user

# 获取当前用户信息
@router.get("/me", response_model=UserSchema)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user


@router.post("/forgot-password")
def forgot_password(request: PasswordResetRequest, db: Session = Depends(get_db)):
    # 查找用户
    db_user = get_user_by_email(db, email=request.email)
    if not db_user:
        # 为了安全，不泄露用户是否存在
        return {"detail": "If the email exists, a password reset code will be sent."}
    
    # 生成并发送密码重置验证码
    reset_code = generate_verification_code()
    update_password_reset_code(db, db_user.id, reset_code)
    send_verification_email(db_user.email, reset_code, "密码重置验证")
    
    return {"detail": "If the email exists, a password reset code will be sent."}

@router.post("/forgot-password/verify")
def verify_forgot_password(request: VerificationCodeVerify, db: Session = Depends(get_db)):
    # 查找用户
    db_user = get_user_by_email(db, email=request.email)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # 检查验证码是否有效
    if not db_user.password_reset_code or db_user.password_reset_code != request.code:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid verification code"
        )
    
    # 检查验证码是否过期
    if not db_user.password_reset_code_created_at or is_code_expired(db_user.password_reset_code_created_at):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Verification code expired"
        )
    
    # 验证码验证成功，允许用户重置密码
    return {"detail": "Verification code verified successfully."}

@router.post("/reset-password")
def reset_password(request: PasswordReset, db: Session = Depends(get_db)):
    # 检查密码是否一致
    if request.new_password != request.confirm_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Passwords do not match"
        )
    
    # 查找用户
    db_user = get_user_by_email(db, email=request.email)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # 检查重置码是否有效
    if not db_user.password_reset_code or db_user.password_reset_code != request.code:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid password reset code"
        )
    
    # 检查重置码是否过期
    if not db_user.password_reset_code_created_at or is_code_expired(db_user.password_reset_code_created_at):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password reset code expired"
        )
    
    # 更新密码
    update_user_password(db, db_user.id, request.new_password)
    
    return {"detail": "Password reset successfully."}