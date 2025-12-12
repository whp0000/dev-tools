from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# 用户相关
class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_admin: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# 认证相关
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

# 工作记录相关
class WorkRecordBase(BaseModel):
    date: str
    content: str

class WorkRecordCreate(WorkRecordBase):
    pass

class WorkRecordUpdate(BaseModel):
    date: Optional[str] = None
    content: Optional[str] = None

class WorkRecord(WorkRecordBase):
    id: int
    user_id: str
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
    user_id: str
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
    user_id: str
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