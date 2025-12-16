from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models.models import WorkRecord
from app.schemas.schemas import WorkRecordCreate, WorkRecordUpdate

def get_work_record(db: Session, record_id: int, user_id: str):
    return db.query(WorkRecord).filter(
        WorkRecord.id == record_id,
        WorkRecord.user_id == user_id
    ).first()

def get_work_records_by_date(db: Session, date: str, user_id: str):
    return db.query(WorkRecord).filter(
        WorkRecord.date == date,
        WorkRecord.user_id == user_id
    ).first()

def get_work_records_by_month(db: Session, year: int, month: int, user_id: str):
    month_format = f"{year:04d}-{month:02d}-"
    return db.query(WorkRecord).filter(
        WorkRecord.date.like(month_format + "%"),
        WorkRecord.user_id == user_id
    ).all()

def create_work_record(db: Session, record: WorkRecordCreate, user_id: str):
    # 手动检查字符长度限制
    if len(record.content) > 1000:
        raise ValueError("工作记录内容不能超过1000个字符")
    
    # 检查是否已存在当天记录
    existing_record = db.query(WorkRecord).filter(
        WorkRecord.user_id == user_id,
        WorkRecord.date == record.date
    ).first()
    
    if existing_record:
        # 如果已存在，则更新内容
        existing_record.content = record.content
        db.commit()
        db.refresh(existing_record)
        return existing_record
    
    # 如果不存在，则创建新记录
    db_record = WorkRecord(
        user_id=user_id,
        date=record.date,
        content=record.content
    )
    
    try:
        db.add(db_record)
        db.commit()
        db.refresh(db_record)
        return db_record
    except IntegrityError:
        # 处理并发情况下的唯一约束冲突
        db.rollback()
        # 再次查询并返回现有记录
        existing_record = db.query(WorkRecord).filter(
            WorkRecord.user_id == user_id,
            WorkRecord.date == record.date
        ).first()
        return existing_record

def update_work_record(db: Session, record_id: int, record: WorkRecordUpdate, user_id: str):
    db_record = get_work_record(db, record_id, user_id)
    if db_record:
        update_data = record.model_dump(exclude_unset=True)
        
        # 手动检查字符长度限制
        if 'content' in update_data and len(update_data['content']) > 1000:
            raise ValueError("工作记录内容不能超过1000个字符")
            
        for field, value in update_data.items():
            setattr(db_record, field, value)
        db.commit()
        db.refresh(db_record)
    return db_record

def delete_work_record(db: Session, record_id: int, user_id: str):
    db_record = get_work_record(db, record_id, user_id)
    if db_record:
        db.delete(db_record)
        db.commit()
        return True
    return False