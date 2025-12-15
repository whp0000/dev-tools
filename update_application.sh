#!/bin/bash

# 脚本说明：从Git拉取最新代码并保留.env文件

# 配置项
BACKEND_DIR="$(pwd)/backend"
ENV_FILE="${BACKEND_DIR}/.env"
GIT_BRANCH="main"  # 默认拉取的分支名

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'  # No Color

echo -e "${YELLOW}===== WHP Tools 应用更新脚本 =====${NC}"

# 检查git命令是否可用
if ! command -v git &> /dev/null; then
    echo -e "${RED}错误：未找到git命令！${NC}"
    exit 1
fi

# 检查是否在Git仓库中
if [ ! -d ".git" ]; then
    echo -e "${RED}错误：当前目录不是Git仓库！${NC}"
    exit 1
fi

# 忽略当前更改并拉取最新代码
echo -e "${GREEN}1. 撤销当前更改并拉取最新代码...${NC}"

# 备份未跟踪的update_application.sh文件（如果存在）
if [ -f "update_application.sh" ] && ! git ls-files --error-unmatch update_application.sh > /dev/null 2>&1; then
    echo -e "${YELLOW}   检测到未跟踪的update_application.sh文件，正在备份...${NC}"
    mv update_application.sh update_application.sh.bak
    echo -e "${GREEN}   ✓ 已备份为update_application.sh.bak${NC}"
fi

git reset --hard
git checkout "${GIT_BRANCH}"
git pull origin "${GIT_BRANCH}"
if [ $? -ne 0 ]; then
    echo -e "${RED}错误：Git拉取失败！${NC}"
    # 如果拉取失败且之前备份了文件，恢复备份
    if [ -f "update_application.sh.bak" ]; then
        mv update_application.sh.bak update_application.sh
        echo -e "${YELLOW}   已恢复备份的update_application.sh文件${NC}"
    fi
    exit 1
fi

# 如果拉取成功且之前备份了文件，删除备份
if [ -f "update_application.sh.bak" ]; then
    rm update_application.sh.bak
    echo -e "${GREEN}   ✓ 已删除临时备份文件${NC}"
fi

# 从备份路径拷贝.env文件
echo -e "${GREEN}2. 从备份路径拷贝.env文件...${NC}"
BACKUP_ENV_PATH="/home/whp/web/.env"
if [ -f "${BACKUP_ENV_PATH}" ]; then
    cp "${BACKUP_ENV_PATH}" "${ENV_FILE}"
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}   ✓ .env文件从 ${BACKUP_ENV_PATH} 拷贝成功${NC}"
    else
        echo -e "${RED}   ✗ .env文件拷贝失败${NC}"
        exit 1
    fi
else
    echo -e "${RED}错误：未找到备份.env文件 ${BACKUP_ENV_PATH}${NC}"
    exit 1
fi

# 检查是否需要更新依赖
echo -e "${GREEN}3. 检查依赖更新...${NC}"
if [ -f "${BACKEND_DIR}/requirements.txt" ]; then
    echo -e "${YELLOW}   检测到requirements.txt，建议运行：pip install -r ${BACKEND_DIR}/requirements.txt${NC}"
    echo -e "${YELLOW}   或手动运行：bash ${BACKEND_DIR}/install_dependencies.sh${NC}"
fi

# 检查是否需要重启服务
echo -e "${GREEN}4. 更新完成！${NC}"
echo -e "${YELLOW}   建议重启服务以应用更新：${NC}"
echo -e "${YELLOW}   - 使用systemctl: systemctl restart whptools-backend.service${NC}"
echo -e "${YELLOW}   - 或手动重启: bash ${BACKEND_DIR}/start_server.sh${NC}"

echo -e "${GREEN}================================${NC}"