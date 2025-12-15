#!/bin/bash

# 激活虚拟环境
source venv/bin/activate

# 启动后端服务（使用nohup在后台运行）
nohup uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4 > server.log 2>&1 &

echo "后端服务已启动！日志文件：server.log"
echo "可以使用以下命令查看日志：tail -f server.log"
echo "使用以下命令停止服务：pkill -f uvicorn"