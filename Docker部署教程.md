# Docker 部署教程

本教程将指导您如何使用 Docker 和 Docker Compose 将 whpTools 应用部署到 Ubuntu 24.04 云服务器上。

## 环境准备

- Ubuntu 24.04 云服务器
- 具有 sudo 权限的用户
- 稳定的网络连接

## 步骤 1：安装 Docker

在 Ubuntu 24.04 上安装 Docker：

```bash
# 更新软件包列表
sudo apt update

# 安装必要的依赖
sudo apt install -y apt-transport-https ca-certificates curl software-properties-common

# 添加 Docker GPG 密钥
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

# 添加 Docker 仓库
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# 更新软件包列表
sudo apt update

# 安装 Docker
sudo apt install -y docker-ce docker-ce-cli containerd.io

# 验证 Docker 安装
sudo docker run hello-world
```

## 步骤 2：安装 Docker Compose

```bash
# 下载 Docker Compose 二进制文件
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose

# 设置执行权限
sudo chmod +x /usr/local/bin/docker-compose

# 验证 Docker Compose 安装
docker-compose --version
```

## 步骤 3：配置 Docker 以无 sudo 运行（可选）

```bash
# 创建 docker 用户组（如果不存在）
sudo groupadd docker

# 将当前用户添加到 docker 组
sudo usermod -aG docker $USER

# 重新登录或执行以下命令以应用更改
newgrp docker

# 验证是否可以无 sudo 运行 Docker
docker run hello-world
```

## 步骤 4：克隆代码仓库

```bash
# 安装 Git
sudo apt install -y git

# 克隆代码仓库
git clone https://github.com/taresolo/whpTools.git

# 进入项目目录
cd whpTools
```

## 步骤 5：配置环境变量

编辑 `docker-compose.yml` 文件，配置数据库和应用的环境变量：

```bash
# 使用 nano 编辑器
nano docker-compose.yml
```

需要修改的配置项：

1. 数据库配置：
   - `MYSQL_ROOT_PASSWORD`：设置数据库 root 用户密码
   - `MYSQL_USER`：设置应用数据库用户
   - `MYSQL_PASSWORD`：设置应用数据库用户密码

2. 后端配置：
   - `SECRET_KEY`：设置 JWT 密钥，建议使用随机生成的字符串

## 步骤 6：构建和运行 Docker 容器

```bash
# 构建并启动所有服务
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看服务日志
docker-compose logs -f
```

## 步骤 7：初始化数据库

```bash
# 进入后端容器
docker-compose exec backend bash

# 初始化数据库
python -m app.db.init_db

# 退出容器
exit
```

## 步骤 8：验证部署结果

1. 前端应用：访问 `http://服务器IP`
2. 后端 API：访问 `http://服务器IP:8000/docs` 查看 API 文档

## 步骤 9：配置 Nginx 反向代理（可选）

如果需要使用域名访问应用，可以配置 Nginx 作为反向代理：

```bash
# 安装 Nginx
sudo apt install -y nginx

# 创建 Nginx 配置文件
sudo nano /etc/nginx/sites-available/whptools
```

添加以下配置：

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:80;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

启用配置并重启 Nginx：

```bash
# 创建符号链接
sudo ln -s /etc/nginx/sites-available/whptools /etc/nginx/sites-enabled/

# 测试 Nginx 配置
sudo nginx -t

# 重启 Nginx
sudo systemctl restart nginx
```

## 步骤 10：配置 SSL 证书（可选）

使用 Let's Encrypt 配置 SSL 证书：

```bash
# 安装 Certbot
sudo apt install -y certbot python3-certbot-nginx

# 获取 SSL 证书
sudo certbot --nginx -d your-domain.com

# 配置自动续订
sudo systemctl enable certbot.timer
```

## 日常维护

### 停止服务

```bash
docker-compose down
```

### 重启服务

```bash
docker-compose restart
```

### 更新服务

```bash
# 拉取最新代码
git pull

# 重新构建并启动服务
docker-compose up -d --build
```

### 查看日志

```bash
# 查看所有服务日志
docker-compose logs -f

# 查看特定服务日志
docker-compose logs -f backend
```

## 常见问题和解决方案

### 1. 数据库连接失败

- 确保数据库服务已启动：`docker-compose ps db`
- 检查数据库配置是否正确：`docker-compose.yml` 中的数据库环境变量
- 查看后端日志：`docker-compose logs backend`

### 2. 前端无法访问后端 API

- 确保后端服务已启动：`docker-compose ps backend`
- 检查前端配置：确认前端 API 地址指向正确的后端服务
- 查看前端和后端日志：`docker-compose logs frontend` 和 `docker-compose logs backend`

### 3. 端口被占用

- 使用 `netstat -tuln` 查看端口占用情况
- 修改 `docker-compose.yml` 中的端口映射，使用未被占用的端口

## 安全建议

1. 不要将敏感信息（如密码、密钥）硬编码到配置文件中
2. 定期更新 Docker 镜像和容器
3. 配置防火墙，只开放必要的端口（如 80、443）
4. 使用 HTTPS 加密传输数据
5. 定期备份数据库

## 联系方式

如有任何问题，请联系项目维护者：
- GitHub Issues：https://github.com/taresolo/whpTools/issues

---

**注意**：本教程仅供参考，实际部署时请根据您的服务器环境和安全需求进行调整。