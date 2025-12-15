# Docker打包流程及本地测试指南

本指南将详细介绍如何在本地环境中使用Docker打包和测试whpTools项目，包括前端、后端和数据库的完整部署流程。

## 环境准备

### 1. 安装Docker Desktop

#### Windows系统
1. 下载Docker Desktop安装包：[https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/)
2. 双击安装程序，按照向导完成安装
3. 启动Docker Desktop，等待Docker服务完全启动
4. 验证安装：打开命令提示符，执行 `docker --version` 和 `docker-compose --version`

#### macOS系统
1. 下载Docker Desktop安装包：[https://www.docker.com/products/docker-desktop/](https://www.docker.com/products/docker-desktop/)
2. 双击安装程序，将Docker图标拖放到Applications文件夹
3. 启动Docker Desktop，等待Docker服务完全启动
4. 验证安装：打开终端，执行 `docker --version` 和 `docker-compose --version`

#### Linux系统
```bash
# 更新包列表
sudo apt update

# 安装Docker引擎
sudo apt install -y docker-ce docker-ce-cli containerd.io

# 安装Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose

# 添加执行权限
sudo chmod +x /usr/local/bin/docker-compose

# 验证安装
docker --version
docker-compose --version
```

### 2. 克隆项目代码

```bash
git clone <项目仓库地址>
cd whpTools
```

如果您已经有项目代码，直接进入项目根目录：

```bash
cd whpTools
```

## 项目结构检查

在开始打包前，请确保项目结构如下：

```
whpTools/
├── frontend/
│   ├── Dockerfile          # 前端Dockerfile
│   ├── nginx.conf          # 前端Nginx配置
│   ├── package.json        # 前端依赖
│   └── src/                # 前端源代码
├── backend/
│   ├── Dockerfile          # 后端Dockerfile
│   ├── main.py             # FastAPI入口
│   ├── requirements.txt    # 后端依赖
│   └── app/                # 后端源代码
└── docker-compose.yml      # Docker Compose配置文件
```

## Docker打包流程

### 1. 配置环境变量

在项目根目录的 `docker-compose.yml` 文件中，根据您的本地环境需求修改以下配置：

```yaml
# 数据库配置
environment:
  MYSQL_ROOT_PASSWORD: your-root-password      # 数据库根密码
  MYSQL_DATABASE: devtools                     # 数据库名称
  MYSQL_USER: whptools-user                    # 数据库用户
  MYSQL_PASSWORD: whptools-password            # 数据库密码

# 后端配置
environment:
  - DB_HOST=db
  - DB_PORT=3306
  - DB_USER=whptools-user
  - DB_PASSWORD=whptools-password
  - DB_NAME=devtools
  - SECRET_KEY=your-secret-key-change-this-in-production  # JWT密钥
```

### 2. 构建Docker镜像

#### 构建单个服务镜像

```bash
# 构建后端镜像
docker-compose build backend

# 构建前端镜像
docker-compose build frontend

# 构建数据库镜像
docker-compose build db
```

#### 构建所有服务镜像

```bash
docker-compose build
```

构建过程中，Docker会执行以下操作：
- 下载基础镜像（Node.js、Python、MySQL）
- 安装项目依赖
- 构建前端应用
- 配置运行环境

构建完成后，可以使用 `docker images` 命令查看生成的镜像。

### 3. 启动服务容器

#### 启动所有服务

```bash
docker-compose up -d
```

`-d` 参数表示在后台运行容器。

#### 启动单个服务

```bash
docker-compose up -d db      # 仅启动数据库
docker-compose up -d backend  # 启动后端服务
docker-compose up -d frontend # 启动前端服务
```

启动过程中，Docker会：
- 创建并启动容器
- 配置网络连接
- 挂载数据卷
- 启动服务进程

### 4. 初始化数据库

第一次启动服务后，需要初始化数据库：

```bash
docker-compose exec backend python -m app.db.init_db
```

该命令会在MySQL中创建必要的数据库和表结构。

## 本地测试流程

### 1. 验证服务状态

```bash
docker-compose ps
```

确保所有服务的状态都是 `Up`。

### 2. 访问前端应用

在浏览器中访问：
```
http://127.0.0.1/
```

您应该能看到whpTools的前端界面。

### 3. 测试API接口

#### 查看API文档

访问Swagger UI：
```
http://127.0.0.1:8000/docs
```

或ReDoc：
```
http://127.0.0.1:8000/redoc
```

#### 测试API端点

使用Postman或curl测试API端点：

```bash
# 测试登录接口
curl -X POST "http://127.0.0.1:8000/api/auth/login" -H "Content-Type: application/json" -d '{"username":"admin","password":"123456"}'

# 测试工具列表接口
curl -X GET "http://127.0.0.1:8000/api/tools/" -H "Authorization: Bearer <token>"
```

### 4. 数据库连接测试

```bash
# 连接到MySQL容器
docker-compose exec db mysql -u whptools-user -pwhptools-password devtools

# 查看数据库表
SHOW TABLES;

# 退出MySQL
EXIT;
```

## 日志查看与调试

### 1. 查看容器日志

```bash
# 查看所有服务日志
docker-compose logs

# 查看单个服务日志
docker-compose logs backend

# 实时查看日志
docker-compose logs -f frontend
```

### 2. 进入容器调试

```bash
# 进入后端容器
docker-compose exec backend bash

# 进入前端容器
docker-compose exec frontend sh

# 进入数据库容器
docker-compose exec db bash
```

### 3. 查看容器内文件

```bash
# 查看前端Nginx配置
docker-compose exec frontend cat /etc/nginx/conf.d/default.conf

# 查看后端环境变量
docker-compose exec backend env
```

## 停止与清理

### 1. 停止服务

```bash
docker-compose stop
```

### 2. 停止并删除容器

```bash
docker-compose down
```

### 3. 删除所有未使用的资源

```bash
docker system prune -a
```

此命令会删除所有未使用的镜像、容器、网络和卷。

### 4. 删除数据卷

```bash
docker-compose down -v
```

此命令会删除所有关联的数据卷，包括数据库数据。

## 常见问题解决

### 1. 端口占用问题

如果启动时遇到端口被占用的错误：

```
Error starting userland proxy: listen tcp 0.0.0.0:80: bind: address already in use
```

解决方法：
- 停止占用端口的服务
- 修改 `docker-compose.yml` 中的端口映射：

```yaml
# 将80端口改为其他端口，如8080
ports:
  - "8080:80"
```

### 2. 数据库连接失败

如果后端服务无法连接到数据库：

```
sqlalchemy.exc.OperationalError: (MySQLdb._exceptions.OperationalError) (2003, "Can't connect to MySQL server on 'db' ([Errno 111] Connection refused)")
```

解决方法：
- 确保数据库容器已经启动
- 检查 `docker-compose.yml` 中的数据库配置是否正确
- 等待数据库完全初始化后再启动后端服务

### 3. 前端500错误

如果访问前端出现500错误：

```
500 Internal Server Error
```

解决方法：
- 查看Nginx错误日志：
  ```bash
  docker-compose exec frontend cat /var/log/nginx/error.log
  ```
- 检查Nginx配置文件是否正确
- 确保后端服务正常运行

### 4. 构建失败

如果构建过程中出现错误：

- 前端构建失败：检查Node.js版本和依赖安装
- 后端构建失败：检查Python版本和依赖安装
- 确保网络连接正常，可以访问Docker Hub

### 5. 环境变量不生效

如果环境变量没有正确加载：

解决方法：
- 检查 `docker-compose.yml` 中的环境变量配置
- 重启服务使环境变量生效
- 进入容器验证环境变量：
  ```bash
  docker-compose exec backend env
  ```

## 优化建议

### 1. 使用.dockerignore文件

在前端和后端目录中创建 `.dockerignore` 文件，排除不必要的文件：

```
# 前端.dockerignore
node_modules/
dist/
.env
.git/

# 后端.dockerignore
venv/
__pycache__/
.env
.git/
```

### 2. 多阶段构建

前端Dockerfile已经使用了多阶段构建，确保生产镜像体积最小。

### 3. 使用命名卷

项目已经使用了命名卷来持久化数据库数据，避免容器删除时数据丢失。

### 4. 健康检查

可以在 `docker-compose.yml` 中添加健康检查：

```yaml
backend:
  # ...
  healthcheck:
    test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
    interval: 30s
    timeout: 10s
    retries: 3
```

## 总结

通过本指南，您可以：
1. 在本地环境中安装和配置Docker
2. 构建whpTools项目的Docker镜像
3. 使用Docker Compose启动完整的应用栈
4. 测试前端应用和API接口
5. 调试和解决常见问题

使用Docker可以确保开发环境和生产环境的一致性，简化部署流程，提高开发效率。

如果您在使用过程中遇到问题，请参考项目的 `README.md` 或联系开发团队获取帮助。