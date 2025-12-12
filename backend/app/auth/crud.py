from sqlalchemy.orm import Session
from app.models.models import User
from app.schemas.schemas import UserCreate
from app.auth.utils import get_password_hash
from datetime import datetime

def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, user: UserCreate):
    db_user = User(
        username=user.username,
        password_hash=get_password_hash(user.password),
        email=user.email,
        email_verified=False,  # 默认邮箱未验证
        is_admin=False  # 默认创建的用户不是管理员
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user_verification_code(db: Session, user_id: int, code: str):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        db_user.verification_code = code
        db_user.verification_code_created_at = datetime.now()
        db.commit()
        db.refresh(db_user)
    return db_user

def verify_user_email(db: Session, user_id: int):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        db_user.email_verified = True
        db_user.verification_code = None
        db_user.verification_code_created_at = None
        db.commit()
        db.refresh(db_user)
    return db_user

def update_password_reset_code(db: Session, user_id: int, code: str):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        db_user.password_reset_code = code
        db_user.password_reset_code_created_at = datetime.now()
        db.commit()
        db.refresh(db_user)
    return db_user

def update_user_password(db: Session, user_id: int, new_password: str):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        db_user.password_hash = get_password_hash(new_password)
        db_user.password_reset_code = None
        db_user.password_reset_code_created_at = None
        db.commit()
        db.refresh(db_user)
    return db_user

def update_password_reset_code(db: Session, user_id: int, code: str):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        db_user.password_reset_code = code
        db_user.password_reset_code_created_at = datetime.now()
        db.commit()
        db.refresh(db_user)
    return db_user

def get_all_users(db: Session):
    return db.query(User).all()