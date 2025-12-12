from sqlalchemy import create_engine, text
from app.config.settings import settings

# 创建数据库引擎
engine = create_engine(settings.DATABASE_URL)

# 执行SQL语句添加新字段
try:
    with engine.connect() as conn:
        # 检查并添加is_admin字段
        result = conn.execute(text("SHOW COLUMNS FROM users LIKE 'is_admin'")).fetchall()
        if not result:
            conn.execute(text("ALTER TABLE users ADD COLUMN is_admin BOOLEAN DEFAULT FALSE NOT NULL"))
            print("Added is_admin column to users table")
        else:
            print("is_admin column already exists")
        
        # 检查并添加email字段
        result = conn.execute(text("SHOW COLUMNS FROM users LIKE 'email'")).fetchall()
        if not result:
            # 先添加允许为空的email字段
            conn.execute(text("ALTER TABLE users ADD COLUMN email VARCHAR(255) UNIQUE NULL DEFAULT NULL"))
            print("Added email column to users table")
        else:
            print("email column already exists")
        
        # 检查并添加email_verified字段
        result = conn.execute(text("SHOW COLUMNS FROM users LIKE 'email_verified'")).fetchall()
        if not result:
            conn.execute(text("ALTER TABLE users ADD COLUMN email_verified BOOLEAN DEFAULT FALSE NOT NULL"))
            print("Added email_verified column to users table")
        else:
            print("email_verified column already exists")
        
        # 检查并添加verification_code字段
        result = conn.execute(text("SHOW COLUMNS FROM users LIKE 'verification_code'")).fetchall()
        if not result:
            conn.execute(text("ALTER TABLE users ADD COLUMN verification_code VARCHAR(255) NULL"))
            print("Added verification_code column to users table")
        else:
            print("verification_code column already exists")
        
        # 检查并添加verification_code_created_at字段
        result = conn.execute(text("SHOW COLUMNS FROM users LIKE 'verification_code_created_at'")).fetchall()
        if not result:
            conn.execute(text("ALTER TABLE users ADD COLUMN verification_code_created_at TIMESTAMP NULL"))
            print("Added verification_code_created_at column to users table")
        else:
            print("verification_code_created_at column already exists")
        
        # 检查并添加password_reset_code字段
        result = conn.execute(text("SHOW COLUMNS FROM users LIKE 'password_reset_code'")).fetchall()
        if not result:
            conn.execute(text("ALTER TABLE users ADD COLUMN password_reset_code VARCHAR(255) NULL"))
            print("Added password_reset_code column to users table")
        else:
            print("password_reset_code column already exists")
        
        # 检查并添加password_reset_code_created_at字段
        result = conn.execute(text("SHOW COLUMNS FROM users LIKE 'password_reset_code_created_at'")).fetchall()
        if not result:
            conn.execute(text("ALTER TABLE users ADD COLUMN password_reset_code_created_at TIMESTAMP NULL"))
            print("Added password_reset_code_created_at column to users table")
        else:
            print("password_reset_code_created_at column already exists")
        
        # 提交事务
        conn.commit()
except Exception as e:
    print(f"Error: {e}")
