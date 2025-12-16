# whpTools 部署指南（不使用 Docker）

## 1. 部署概述

本指南将指导您如何在云服务器上部署 whpTools 应用，包括前端和后端服务。

### 前提条件

- 云服务器已安装 Nginx 和 MySQL
- 云服务器已安装 Python 3.8+
- 您已获取云服务器的 SSH 访问权限
## 前端打包
npm run build 
## 2. 前端部署

### 2.1 构建前端应用

前端应用已在本地构建完成，生成了 `dist` 目录。您需要将此目录上传到云服务器。

### 2.2 上传前端文件

使用 SCP 或其他文件传输工具将前端 `dist` 目录上传到云服务器：

```bash
scp -r ./frontend/dist user@your-cloud-server:/path/to/frontend/
```

## 3. 后端部署

### 3.1 上传后端代码

将后端代码上传到云服务器：

```bash
scp -r ./backend user@your-cloud-server:/path/to/backend/
```

### 3.2 配置环境变量

1. 登录云服务器，进入后端目录：
   ```bash
   cd /path/to/backend/
   ```

2. 修改 `.env` 文件，配置数据库连接等信息：
   ```bash
   vim .env
   ```

   重点修改以下配置：
   ```
   # 数据库配置
   DB_HOST=your-cloud-mysql-host  # 通常是 localhost
   DB_PORT=3306
   DB_USER=your-mysql-username
   DB_PASSWORD=your-mysql-password
   DB_NAME=devtools
   
   # CORS配置
   CORS_ORIGINS=["http://your-domain.com"]  # 您的域名
   ```

### 3.3 安装后端依赖

1. 运行依赖安装脚本：
   ```bash
   bash install_dependencies.sh
   ```

   或者手动执行以下步骤：
   ```bash
   # 创建虚拟环境
   python3 -m venv venv
   
   # 激活虚拟环境
   source venv/bin/activate
   
   # 安装依赖
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

### 3.4 初始化数据库

1. 激活虚拟环境：
   ```bash
   source venv/bin/activate
   ```

2. 运行数据库初始化：
   ```bash
   python -c "from app.db.database import engine; from app.models import models; models.Base.metadata.create_all(bind=engine)"
   ```

### 3.5 启动后端服务

1. 使用启动脚本启动服务：
   ```bash
   bash start_server.sh
   ```

   或者手动启动：
   ```bash
   source venv/bin/activate
   nohup uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4 > server.log 2>&1 &
   ```

2. 查看服务状态：
   ```bash
   tail -f server.log
   ```

## 4. Nginx 配置

### 4.1 配置 Nginx

1. 复制 Nginx 配置模板到云服务器：
   ```bash
   scp ./nginx.conf.template user@your-cloud-server:/path/to/nginx.conf
   ```

2. 修改 Nginx 配置文件：
   ```bash
   vim /path/to/nginx.conf
   ```

   重点修改以下配置：
   ```nginx
   server_name your-domain.com;  # 您的域名
   root /path/to/frontend/dist;  # 前端 dist 目录路径
   ```

3. 将配置文件复制到 Nginx 配置目录：
   ```bash
   sudo cp /path/to/nginx.conf /etc/nginx/sites-available/whptools
   ```

4. 创建符号链接：
   ```bash
   sudo ln -s /etc/nginx/sites-available/whptools /etc/nginx/sites-enabled/
   ```

### 4.2 测试并重启 Nginx

1. 测试 Nginx 配置：
   ```bash
   sudo nginx -t
   ```

2. 重启 Nginx：
   ```bash
   sudo systemctl restart nginx
   ```

## 5. 测试连接

1. 访问前端应用：
   ```
   http://your-domain.com
   ```

2. 测试后端 API：
   ```
   http://your-domain.com/api
   ```

## 6. 常见问题

### 6.1 数据库连接失败

- 确保 MySQL 服务正在运行
- 检查 `.env` 文件中的数据库配置是否正确
- 确保 MySQL 用户具有正确的权限

### 6.2 前端页面 404

- 检查 Nginx 配置中的 `root` 路径是否正确
- 确保前端 `dist` 目录已正确上传

### 6.3 API 请求 502

- 检查后端服务是否正在运行
- 检查 Nginx 配置中的 `proxy_pass` 地址是否正确

## 7. 维护

### 7.1 停止后端服务

```bash
pkill -f uvicorn
```

### 7.2 更新应用

1. 更新前端：
   - 重新构建前端
   - 上传新的 `dist` 目录
   - 清除浏览器缓存

2. 更新后端：
   - 上传新的后端代码
   - 激活虚拟环境
   - 安装新的依赖（如果有）
   - 重启后端服务

---

部署完成后，您的 whpTools 应用应该可以正常运行了！如果遇到任何问题，请参考常见问题部分或联系技术支持。