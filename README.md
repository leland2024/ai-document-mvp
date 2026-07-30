# 知识库文稿辅助系统 MVP

一个可本地运行的知识库文稿辅助系统示例。前端使用 Vue 3 + Vite，后端使用 FastAPI；当前 Dify 集成仅返回模拟内容，不会访问任何局域网或外部服务。

## 功能

- 输入主题、文稿类型和补充要求，生成模拟文稿
- 选择保守拓展、政策增强或案例增强，并在生成内容中保留相应的事实与来源边界
- 查看知识库统计和最近文稿
- `GET /api/health` 健康检查
- Docker Compose 一键启动前后端

## 目录结构

```text
.
├── frontend/          # Vue 3 + Vite
├── backend/           # FastAPI
├── docker-compose.yml
└── .env.example
```

## Docker Compose 启动（推荐）

```bash
cp .env.example .env
docker compose up --build
```

启动后访问：

- 前端：http://localhost:5173
- 后端 API：http://localhost:8000
- Swagger 文档：http://localhost:8000/docs
- 健康检查：http://localhost:8000/api/health

停止服务：

```bash
docker compose down
```

## 本地开发

需要 Node.js 20+ 和 Python 3.11+。

### 后端

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 前端

打开另一个终端：

```bash
cd frontend
npm install
npm run dev
```

Vite 开发服务器会将 `/api` 请求代理到 `http://localhost:8000`。

## 环境变量

复制 `.env.example` 为 `.env` 后按需修改。`DIFY_MOCK_MODE` 默认且必须保持为 `true`；MVP 不会尝试连接 `DIFY_API_URL`。变量仅为后续真实集成预留，请勿提交真实密钥。

## 基础检查

```bash
cd frontend && npm run build
cd ../backend && python -m pytest
```
