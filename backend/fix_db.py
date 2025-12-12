from sqlalchemy import create_engine, text
from app.config.settings import settings

# 创建数据库引擎
engine = create_engine(settings.DATABASE_URL)

# 执行SQL语句添加is_admin字段
try:
    with engine.connect() as conn:
        # 检查是否已存在is_admin字段
        result = conn.execute(text("SHOW COLUMNS FROM users LIKE 'is_admin'")).fetchall()
        if not result:
            # 添加is_admin字段
            conn.execute(text("ALTER TABLE users ADD COLUMN is_admin BOOLEAN DEFAULT FALSE NOT NULL"))
            print("Added is_admin column to users table")
        else:
            print("is_admin column already exists")
        
        # 提交事务
        conn.commit()
except Exception as e:
    print(f"Error: {e}")
