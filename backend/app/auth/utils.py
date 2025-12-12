from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import JWTError, jwt
from app.config.settings import settings

# 密码加密上下文
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

# 密码验证
def verify_password(plain_password: str, hashed_password: str) -> bool:
    # 前端已经使用SHA-256进行了哈希，所以直接用哈希值验证
    # 注意：pbkdf2_sha256的verify方法会自动处理内部的哈希逻辑
    return pwd_context.verify(plain_password, hashed_password)

# 获取密码哈希
def get_password_hash(password: str) -> str:
    # 前端已经使用SHA-256进行了哈希，所以直接对哈希值进行二次哈希
    # bcrypt限制密码长度为72字节
    truncated_password = password[:72]
    return pwd_context.hash(truncated_password)

# 创建访问令牌
def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(days=settings.ACCESS_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt

# 验证访问令牌
def verify_token(token: str, credentials_exception):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        return username
    except JWTError:
        raise credentials_exception