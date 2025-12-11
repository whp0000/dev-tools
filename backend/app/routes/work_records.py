from fastapi import APIRouter, Depends, HTTPException, status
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

router = APIRouter(prefix="/work-records", tags=["work-records"])

# 获取指定日期的工作记录
@router.get("/{date}", response_model=WorkRecord)
def read_work_records(
    date: str,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    record = get_work_records_by_date(db, date, current_user)
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found"
        )
    return record

# 获取指定月份的工作记录
@router.get("/month/{year}/{month}", response_model=List[WorkRecord])
def read_work_records_by_month(
    year: int,
    month: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    return get_work_records_by_month(db, year, month, current_user)

# 获取单个工作记录
@router.get("/id/{record_id}", response_model=WorkRecord)
def read_work_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    record = get_work_record(db, record_id, current_user)
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found or not authorized"
        )
    return record

# 创建工作记录
@router.post("", response_model=WorkRecord)
def create_work_record_route(
    record: WorkRecordCreate,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    return create_work_record(db, record, current_user)

# 更新工作记录
@router.put("/{record_id}", response_model=WorkRecord)
def update_work_record_route(
    record_id: int,
    record: WorkRecordUpdate,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    db_record = update_work_record(db, record_id, record, current_user)
    if not db_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found or not authorized"
        )
    return db_record

# 删除工作记录
@router.delete("/{record_id}")
def delete_work_record_route(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    success = delete_work_record(db, record_id, current_user)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found or not authorized"
        )
    return {"message": "Record deleted successfully"}