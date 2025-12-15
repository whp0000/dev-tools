# Docker镜像更新步骤

本文档详细说明如何更新whpTools项目的Docker镜像，以反映前后端代码的最新更改。

## 前提条件

1. 已安装Docker和Docker Compose
2. 项目代码已修改并准备好更新
3. 当前工作目录在项目根目录（包含docker-compose.yml文件）

## 步骤1：停止并移除现有容器

首先，我们需要停止并移除当前运行的容器：

```bash
docker-compose down
```

## 步骤2：重新构建镜像

使用Docker Compose重新构建包含最新代码更改的镜像：

```bash
docker-compose up -d --build
```

- `-d`：在后台运行容器
- `--build`：强制重新构建镜像

## 步骤3：验证容器状态

检查容器是否成功启动：

```bash
docker-compose ps
```

您应该看到所有容器（前端、后端和数据库）都处于`Up`状态。

## 步骤4：查看容器日志（可选）

如果需要检查容器启动日志以确认一切正常：

```bash
# 查看前端容器日志
docker logs whptools-frontend

# 查看后端容器日志
docker logs whptools-backend
```

## 步骤5：验证应用功能

访问应用程序以确认更新后的功能正常工作：

- 前端应用：http://127.0.0.1/
- API文档：http://127.0.0.1:8000/docs

## 常见问题解决

### 镜像构建失败

如果镜像构建失败，请检查以下几点：

1. 代码中是否有语法错误
2. 依赖项是否正确安装
3. Dockerfile中的命令是否正确

### 容器启动失败

如果容器启动失败，使用以下命令查看详细日志：

```bash
docker-compose logs --tail=100
```

### 端口冲突

如果遇到端口冲突，请检查是否有其他服务占用了所需端口，并在必要时修改docker-compose.yml中的端口映射。

## 完整更新脚本

您可以将以下命令保存为脚本文件（如update-docker.sh）以便快速执行：

```bash
#!/bin/bash

echo "停止并移除现有容器..."
docker-compose down

echo "重新构建并启动容器..."
docker-compose up -d --build

echo "查看容器状态..."
docker-compose ps

echo "更新完成！"
```

## 注意事项

1. 数据库容器通常不需要重新构建，因为数据存储在卷中
2. 每次更新代码后都需要执行此流程以确保镜像反映最新更改
3. 在生产环境中，建议先在测试环境中验证更新后再部署到生产环境