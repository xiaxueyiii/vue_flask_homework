# Vue + Flask 课程作业

本仓库为课程作业项目，包含前端 Vue 项目和后端 Flask 项目，主要实现科研管理模块中的科研项目增删改查功能。

## 项目结构

```text
frontend/   前端项目，基于 Vue、Vite、Element Plus
backend/    后端项目，基于 Flask、SQLAlchemy、MySQL
```

## 核心功能

- 用户登录后进入后台管理系统
- 侧边栏展示「科研管理」
- 科研项目列表查询与分页展示
- 科研项目新增
- 科研项目修改
- 科研项目单条删除和批量删除
- 后端使用软删除方式处理删除操作

## 前端运行

```bash
cd frontend
npm install
npm run dev
```

前端默认访问地址：

```text
http://localhost:7788
```

## 后端运行

```bash
cd backend
pip install -e .
python src/main.py
```

后端默认端口：

```text
http://127.0.0.1:5000
```

## 数据库说明

后端默认使用 MySQL，数据库配置可参考：

```text
backend/.env.example
```

需要根据本机 MySQL 情况创建 `.env` 文件，并配置数据库账号、密码和数据库名。

## 主要代码位置

前端科研项目页面：

```text
frontend/src/views/research/project/index.vue
```

前端科研项目接口：

```text
frontend/src/api/research/project.ts
```

后端科研项目路由：

```text
backend/src/apps/routes/project_info_routes.py
```

后端科研项目数据库操作：

```text
backend/src/db/services/project_info_service.py
```
