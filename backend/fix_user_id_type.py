from sqlalchemy import create_engine, text
from app.config.settings import settings

# 创建数据库引擎
engine = create_engine(settings.DATABASE_URL)

# 执行SQL语句修改user_id字段类型
try:
    with engine.connect() as conn:
        # 修改work_records表的user_id字段
        conn.execute(text("ALTER TABLE work_records MODIFY COLUMN user_id INT NOT NULL"))
        print("Modified work_records.user_id to INT")
        
        # 修改tool_usage表的user_id字段
        conn.execute(text("ALTER TABLE tool_usage MODIFY COLUMN user_id INT NOT NULL"))
        print("Modified tool_usage.user_id to INT")
        
        # 修改login_records表的user_id字段
        conn.execute(text("ALTER TABLE login_records MODIFY COLUMN user_id INT NOT NULL"))
        print("Modified login_records.user_id to INT")
        
        # 提交事务
        conn.commit()
except Exception as e:
    print(f"Error: {e}")
