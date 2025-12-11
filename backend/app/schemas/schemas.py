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