from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from typing import List

from app.db.database import get_db
from app.auth.routes import get_current_user
from app.schemas.schemas import WorkRecord, WorkRecordCreate, WorkRecordUpdate
from app.routes.work_records_crud import (
    get_work_record,
    get_work_records_by_date,
    get_work_records_by_month,
    create_work_record,
    update_work_record,
    delete_work_record
)
from app.models.models import ToolUsage

router = APIRouter(prefix="/work-records", tags=["work-records"])

# 获取指定日期的工作记录
@router.get("/{date}", response_model=WorkRecord)
def read_work_records(
    request: Request,
    date: str,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    record = get_work_records_by_date(db, date, current_user.id)
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found"
        )
    
    # 记录工具使用情况
    tool_usage = ToolUsage(
        user_id=current_user.id,
        tool_name="工作记录",
        ip_address=request.client.host if request.client else "unknown",
        user_agent=request.headers.get("user-agent", "unknown")
    )
    db.add(tool_usage)
    db.commit()
    
    return record

# 获取指定月份的工作记录
@router.get("/month/{year}/{month}", response_model=List[WorkRecord])
def read_work_records_by_month(
    request: Request,
    year: int,
    month: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    records = get_work_records_by_month(db, year, month, current_user.id)
    
    # 记录工具使用情况
    tool_usage = ToolUsage(
        user_id=current_user.id,
        tool_name="工作记录",
        ip_address=request.client.host if request.client else "unknown",
        user_agent=request.headers.get("user-agent", "unknown")
    )
    db.add(tool_usage)
    db.commit()
    
    return records

# 获取单个工作记录
@router.get("/id/{record_id}", response_model=WorkRecord)
def read_work_record(
    request: Request,
    record_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    record = get_work_record(db, record_id, current_user.id)
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found or not authorized"
        )
    
    # 记录工具使用情况
    tool_usage = ToolUsage(
        user_id=current_user.id,
        tool_name="工作记录",
        ip_address=request.client.host if request.client else "unknown",
        user_agent=request.headers.get("user-agent", "unknown")
    )
    db.add(tool_usage)
    db.commit()
    
    return record

# 创建工作记录
@router.post("", response_model=WorkRecord)
def create_work_record_route(
    request: Request,
    record: WorkRecordCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        created_record = create_work_record(db, record, current_user.id)
        
        # 记录工具使用情况
        tool_usage = ToolUsage(
            user_id=current_user.id,
            tool_name="工作记录",
            ip_address=request.client.host if request.client else "unknown",
            user_agent=request.headers.get("user-agent", "unknown")
        )
        db.add(tool_usage)
        db.commit()
        
        return created_record
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )

# 更新工作记录
@router.put("/{record_id}", response_model=WorkRecord)
def update_work_record_route(
    request: Request,
    record_id: int,
    record: WorkRecordUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        db_record = update_work_record(db, record_id, record, current_user.id)
        if not db_record:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Record not found or not authorized"
            )
        
        # 记录工具使用情况
        tool_usage = ToolUsage(
            user_id=current_user.id,
            tool_name="工作记录",
            ip_address=request.client.host if request.client else "unknown",
            user_agent=request.headers.get("user-agent", "unknown")
        )
        db.add(tool_usage)
        db.commit()
        
        return db_record
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )

# 删除工作记录
@router.delete("/{record_id}")
def delete_work_record_route(
    request: Request,
    record_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    success = delete_work_record(db, record_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found or not authorized"
        )
    
    # 记录工具使用情况
    tool_usage = ToolUsage(
        user_id=current_user.id,
        tool_name="工作记录",
        ip_address=request.client.host if request.client else "unknown",
        user_agent=request.headers.get("user-agent", "unknown")
    )
    db.add(tool_usage)
    db.commit()
    
    return {"message": "Record deleted successfully"}