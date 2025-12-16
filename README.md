The project is a backend application written in Python using the FastAPI framework. It provides a set of tools and functionalities, including user authentication and work record management. Below is the README.md tailored for this project:

---

# Dev Tools 全栈项目

这是一个基于 FastAPI + Vue 3 的全栈项目，提供工具列表、用户认证和工作记录管理功能。

## 演示地址

[www.whping.top](http://www.whping.top)

## 项目结构

```
├── backend/                 # 后端服务（FastAPI）
│   ├── app/
│   │   ├── auth/              # 用户认证相关模块
│   │   ├── config/            # 配置文件
│   │   ├── db/                # 数据库相关模块
│   │   ├── models/            # 数据库模型
│   │   ├── routes/            # 路由定义
│   │   └── schemas/           # Pydantic 模型定义
│   ├── main.py                # 应用启动文件
│   └── requirements.txt       # 依赖列表
├── frontend/                # 前端应用（Vue 3）
│   ├── src/
│   │   ├── assets/            # 静态资源
│   │   ├── components/        # Vue 组件
│   │   ├── router/            # 路由配置
│   │   ├── stores/            # Pinia 状态管理
│   │   ├── views/             # 页面视图
│   │   ├── App.vue            # 根组件
│   │   ├── main.js            # 应用入口
│   │   └── style.css          # 全局样式
│   ├── index.html             # HTML 模板
│   └── package.json           # 依赖配置
└── docker-compose.yml        # Docker 容器编排
```

## 功能模块

### 后端功能

#### 用户认证

- **注册**：创建新用户。
- **登录**：获取访问令牌。
- **获取当前用户**：验证令牌并获取当前用户信息。

#### 工具列表

- **获取工具列表**：返回工具的模拟数据。

#### 工作记录管理

- **创建记录**：添加新的工作记录。
- **读取记录**：根据日期、月份或记录ID获取工作记录。
- **更新记录**：修改现有工作记录。
- **删除记录**：移除工作记录。
- **按月份查询**：获取特定月份的所有工作记录。

### 前端功能

#### 用户认证界面

- **登录**：支持用户名/密码登录和邮箱验证码登录。
- **注册**：创建新用户账号。
- **忘记密码**：通过邮箱验证码重置密码。
- **邮箱验证**：注册和重置密码时的邮箱验证功能。

#### 工具列表

- **工具展示**：展示所有可用工具。
- **工具分类**：根据工具类型进行分类展示。

#### 工作记录管理

- **记录创建**：添加新的工作记录。
- **记录查询**：根据日期、月份或ID查询工作记录。
- **记录编辑**：修改现有工作记录。
- **记录删除**：删除不需要的工作记录。
- **数据统计**：按月份统计工作记录。

#### 管理后台

- **用户管理**：管理系统用户。
- **权限控制**：控制用户访问权限。

#### 版本管理

- **版本显示**：显示前端和后端版本号。
- **自动检测**：应用启动时自动检测后端版本。

## 技术栈

### 后端技术栈

- **FastAPI**: 用于构建高性能的API。
- **SQLAlchemy**: 用于数据库操作。
- **Pydantic**: 用于数据验证和模型。
- **Bcrypt**: 用于密码哈希处理。
- **JWT**: 用于生成和验证访问令牌。

### 前端技术栈

- **Vue 3**: 渐进式JavaScript框架。
- **Vite**: 新一代前端构建工具。
- **Element Plus**: 基于Vue 3的UI组件库。
- **Pinia**: Vue 3的状态管理库。
- **Vue Router**: Vue 3的路由管理器。
- **Axios**: 基于Promise的HTTP客户端。
- **Crypto-js**: 加密算法库。

## 安装步骤

### 后端安装

1. 创建虚拟环境：
   ```bash
   python -m venv venv
   ```

2. 激活虚拟环境：
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Unix 或 Linux:
     ```bash
     source venv/bin/activate
     ```

3. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

4. 初始化数据库：
   ```bash
   python app/db/init_db.py
   ```

5. 启动应用：
   ```bash
   uvicorn main:app --reload
   ```

### 前端安装

1. 安装依赖：
   ```bash
   npm install
   ```

2. 启动开发服务器：
   ```bash
   npm run dev
   ```

3. 构建生产版本：
   ```bash
   npm run build
   ```

## 使用方法

访问 `/docs` 路径以查看和测试API文档。

## 数据库配置

数据库配置可通过 `app/config/settings.py` 中的 `Settings` 类进行调整。

## 许可证

本项目使用 MIT 许可证。

--- 

以上内容为项目的基本描述和使用指南，具体实现细节可参考各模块源码。