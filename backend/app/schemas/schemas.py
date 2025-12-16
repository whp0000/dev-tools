from pydantic import BaseModel, Field
from pydantic.types import StringConstraints
from datetime import datetime
from typing import Optional

# 用户相关
class UserBase(BaseModel):
    username: str
    email: Optional[str] = None

class UserCreate(UserBase):
    password: str
    confirm_password: str  # 确认密码
    email: str  # 注册时必须提供邮箱

class User(UserBase):
    id: int
    is_admin: bool
    email_verified: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# 验证码相关
class VerificationCodeRequest(BaseModel):
    email: str

class VerificationCodeVerify(BaseModel):
    email: str
    code: str

# 邮箱登录相关
class EmailLogin(BaseModel):
    email: str
    code: str

# 密码登录相关
class PasswordLogin(BaseModel):
    username: str
    password: str

# 密码重置相关
class PasswordResetRequest(BaseModel):
    email: str

class PasswordReset(BaseModel):
    email: str
    code: str
    new_password: str
    confirm_password: str  # 确认新密码

# 认证相关
class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

# 工作记录相关
class WorkRecordBase(BaseModel):
    date: str
    content: str = Field(..., max_length=1000, description="工作记录内容，最多1000个字符")

class WorkRecordCreate(WorkRecordBase):
    pass

class WorkRecordUpdate(BaseModel):
    date: Optional[str] = None
    content: Optional[str] = Field(None, max_length=1000, description="工作记录内容，最多1000个字符")

class WorkRecord(WorkRecordBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# 工具相关
class Tool(BaseModel):
    id: int
    name: str
    author: str
    status: str

# 工具使用记录相关
class ToolUsageBase(BaseModel):
    user_id: int
    tool_name: str
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None

class ToolUsageCreate(ToolUsageBase):
    pass

class ToolUsage(ToolUsageBase):
    id: int
    usage_time: datetime
    
    class Config:
        from_attributes = True

# 登录记录相关
class LoginRecordBase(BaseModel):
    user_id: int
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    login_status: str = "success"

class LoginRecordCreate(LoginRecordBase):
    pass

class LoginRecord(LoginRecordBase):
    id: int
    login_time: datetime
    
    class Config:
        from_attributes = True

# 注册记录相关
class RegisterRecordBase(BaseModel):
    user_id: Optional[int] = None
    username: str
    email: str
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    register_status: str = "success"

class RegisterRecordCreate(RegisterRecordBase):
    pass

class RegisterRecord(RegisterRecordBase):
    id: int
    register_time: datetime
    
    class Config:
        from_attributes = True