#!/bin/bash

# 安装Python3和pip
sudo apt update
sudo apt install -y python3 python3-pip python3-venv

# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install --upgrade pip
pip install -r requirements.txt

# 初始化数据库
echo "正在初始化数据库..."

# 第一步：创建数据库（如果不存在）
echo "正在检查并创建数据库..."
python -m app.db.init_db

# 第二步：创建数据库表结构
echo "正在创建数据库表结构..."
python -c "from app.db.database import engine; from app.models import models; models.Base.metadata.create_all(bind=engine)"

echo "数据库初始化完成！"

# 退出虚拟环境
deactivate

echo "依赖安装完成！请在启动服务前激活虚拟环境：source venv/bin/activate"