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

# 退出虚拟环境
deactivate

echo "依赖安装完成！请在启动服务前激活虚拟环境：source venv/bin/activate"