from fastapi import APIRouter
from typing import List
from app.schemas.schemas import Tool

router = APIRouter(prefix="/tools", tags=["tools"])

@router.get("", response_model=List[Tool])
def get_tools():
    # 返回工具列表（模拟数据）
    tools = [
        {"id": 1, "name": "工作记录", "author": "王海平", "status": "active"},
        {"id": 2, "name": "待开发", "author": "", "status": "pending"},
        {"id": 3, "name": "待开发", "author": "", "status": "pending"},
        {"id": 4, "name": "待开发", "author": "", "status": "pending"}
    ]
    return tools