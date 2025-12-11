import mysql.connector
from mysql.connector import Error
from app.config.settings import settings

def create_database():
    try:
        # 连接到MySQL服务器（不指定数据库）
        conn = mysql.connector.connect(
            host=settings.DB_HOST,
            port=settings.DB_PORT,
            user=settings.DB_USER,
            password=settings.DB_PASSWORD
        )
        
        if conn.is_connected():
            cursor = conn.cursor()
            
            # 创建数据库（如果不存在）
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {settings.DB_NAME} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            print(f"数据库 {settings.DB_NAME} 创建成功或已存在")
            
            cursor.close()
            conn.close()
            
    except Error as e:
        print(f"数据库连接错误: {str(e)}")
        return False
    
    return True

if __name__ == "__main__":
    create_database()