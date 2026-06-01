# 后端环境搭建教程

本教程详细介绍后端项目的结构、配置和运行方式。

## 一、Python 环境管理

本项目使用 Anaconda 管理 Python 环境，这样可以避免不同项目之间的依赖冲突。

### 1.1 创建独立环境

```bash
# 创建 Python 3.11 环境，名称为 ai-agent
conda create -n ai-agent python=3.11 -y

# 激活环境
conda activate ai-agent
```

### 1.2 环境管理常用命令

```bash
# 查看所有 conda 环境
conda env list

# 切换到其他环境
conda activate 环境名

# 退出当前环境
conda deactivate

# 删除环境（谨慎使用）
conda env remove -n ai-agent
```

## 二、依赖说明

后端的所有依赖都记录在 `backend/requirements.txt` 文件中。以下是各依赖的用途：

| 依赖包 | 版本 | 用途 |
|-------|------|------|
| fastapi | 0.109.0 | Web 框架，提供 REST API |
| uvicorn | 0.27.0 | ASGI 服务器，运行 FastAPI |
| sqlalchemy | 2.0.25 | ORM 框架，操作数据库 |
| pydantic | 2.5.3 | 数据验证和序列化 |
| pydantic-settings | 2.1.0 | 配置文件管理 |
| python-dotenv | 1.0.0 | 读取 .env 环境变量 |
| langchain | 0.1.4 | LLM 应用开发框架 |
| langchain-openai | 0.0.5 | LangChain 的 OpenAI 集成 |
| openai | 1.12.0 | OpenAI 官方 Python SDK |
| anthropic | 0.18.0 | Anthropic 官方 Python SDK |
| loguru | 0.7.2 | 日志库 |
| python-multipart | 0.0.6 | 处理文件上传 |
| httpx | 0.26.0 | 异步 HTTP 客户端 |
| pytest | 7.4.4 | 测试框架 |
| pytest-asyncio | 0.23.3 | 异步测试支持 |

### 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

如果需要添加新的依赖：

```bash
# 安装新包
pip install 包名

# 更新 requirements.txt
pip freeze > requirements.txt
```

## 三、项目结构详解

```
backend/
├── app/
│   ├── api/                    # API 路由层
│   │   ├── __init__.py
│   │   ├── agents.py           # Agent CRUD 接口
│   │   ├── workflows.py        # 工作流 CRUD 和执行接口
│   │   ├── llm.py              # LLM 配置管理接口
│   │   ├── prompts.py          # Prompt 模板接口
│   │   └── history.py          # 执行历史查询接口
│   ├── core/                   # 核心业务引擎
│   │   ├── __init__.py
│   │   ├── agent_engine.py     # Agent 创建和执行引擎
│   │   ├── workflow_engine.py  # 工作流解析和执行引擎
│   │   └── llm_manager.py      # LLM 统一调用管理
│   ├── models/                 # 数据库模型层
│   │   ├── __init__.py
│   │   ├── database.py         # 数据库连接和会话配置
│   │   ├── agent.py            # Agent 数据表模型
│   │   ├── workflow.py         # 工作流数据表模型
│   │   ├── llm.py              # LLM 配置数据表模型
│   │   ├── prompt.py           # Prompt 模板数据表模型
│   │   └── history.py          # 执行历史数据表模型
│   ├── schemas/                # Pydantic 数据模型
│   │   ├── __init__.py
│   │   ├── agent.py            # Agent 请求/响应模型
│   │   ├── workflow.py         # 工作流请求/响应模型
│   │   ├── llm.py              # LLM 请求/响应模型
│   │   ├── prompt.py           # Prompt 请求/响应模型
│   │   └── history.py          # 历史请求/响应模型
│   ├── services/               # 业务逻辑层
│   │   ├── __init__.py
│   │   ├── agent_service.py    # Agent 业务逻辑
│   │   ├── workflow_service.py # 工作流业务逻辑
│   │   └── llm_service.py      # LLM 业务逻辑
│   ├── utils/                  # 工具函数
│   │   └── helpers.py
│   ├── config.py               # 应用配置
│   └── main.py                 # 应用入口
├── data/                       # 数据库文件目录（自动创建）
├── logs/                       # 日志文件目录
├── tests/                      # 测试文件
├── requirements.txt            # Python 依赖
└── .env.example                # 环境变量模板
```

### 各层职责说明

**API 层（api/）**：处理 HTTP 请求，定义 URL 路由，调用 Service 层处理业务逻辑。每个文件对应一个功能模块的接口。

**核心引擎层（core/）**：包含项目的核心业务逻辑。`agent_engine.py` 负责创建和执行各种类型的 Agent；`workflow_engine.py` 负责解析工作流定义并按顺序执行节点；`llm_manager.py` 统一管理不同 LLM 提供商的调用。

**模型层（models/）**：定义数据库表结构，使用 SQLAlchemy ORM。`database.py` 负责创建数据库引擎和会话。

**Schema 层（schemas/）**：使用 Pydantic 定义 API 的请求和响应数据结构，用于数据验证和序列化。

**Service 层（services/）**：业务逻辑层，连接 API 层和核心引擎，处理具体的业务流程。

## 四、配置文件说明

### 4.1 环境变量文件（.env）

`.env` 文件用于存放敏感配置信息，不会被提交到 Git 仓库。

```bash
# 复制模板
cp .env.example .env
```

`.env` 文件内容说明：

```env
# 数据库连接地址，默认使用 SQLite
DATABASE_URL=sqlite:///./data/database.db

# OpenAI API 密钥
# 获取地址：https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-你的密钥

# Anthropic API 密钥
# 获取地址：https://console.anthropic.com/
ANTHROPIC_API_KEY=sk-ant-你的密钥

# 应用安全密钥，用于签名等
# 可以使用任意字符串，建议使用随机生成的长字符串
SECRET_KEY=your_random_secret_key

# 调试模式，开发时设为 True，生产环境设为 False
DEBUG=True

# 服务器监听地址
HOST=0.0.0.0

# 服务器端口
PORT=8000
```

### 4.2 应用配置（config.py）

`app/config.py` 使用 Pydantic Settings 读取环境变量，并提供默认值：

```python
# 默认支持的 OpenAI 模型
OPENAI_MODELS = ["gpt-4o", "gpt-4", "gpt-3.5-turbo"]

# 默认支持的 Anthropic 模型
ANTHROPIC_MODELS = ["claude-sonnet-4-20250514", "claude-3-opus-20240229"]

# CORS 允许的前端地址
CORS_ORIGINS = ["http://localhost:5173", "http://localhost:3000"]
```

## 五、数据库说明

项目使用 SQLite 作为数据库，数据文件存储在 `backend/data/database.db`。

SQLite 的优点：
- 无需安装额外的数据库服务
- 数据以单个文件形式存储，方便备份
- 适合开发和小型部署

首次启动后端时，会自动创建 `data/` 目录和数据库文件，并初始化所有数据表。

### 数据表

| 表名 | 说明 |
|------|------|
| agents | Agent 配置信息 |
| workflows | 工作流定义 |
| llm_configs | LLM 提供商配置 |
| prompts | Prompt 模板 |
| execution_history | 工作流执行历史 |

## 六、运行后端

### 6.1 开发模式运行

```bash
cd backend
conda activate ai-agent

# 使用 uvicorn 启动，--reload 表示代码修改后自动重启
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 6.2 直接运行

```bash
python app/main.py
```

### 6.3 运行测试

```bash
cd backend
pytest tests/ -v
```

## 七、API 文档

后端启动后，可以通过以下地址访问自动生成的 API 文档：

- **Swagger UI**：http://localhost:8000/docs - 交互式 API 文档，可以直接在页面上测试接口
- **ReDoc**：http://localhost:8000/redoc - 另一种格式的 API 文档

### 主要 API 接口

#### 工作流接口

```
GET    /api/workflows        - 获取所有工作流
POST   /api/workflows        - 创建新工作流
GET    /api/workflows/{id}   - 获取指定工作流
PUT    /api/workflows/{id}   - 更新工作流
DELETE /api/workflows/{id}   - 删除工作流
POST   /api/workflows/{id}/execute - 执行工作流
```

#### Agent 接口

```
GET    /api/agents           - 获取所有 Agent
POST   /api/agents           - 创建新 Agent
GET    /api/agents/{id}      - 获取指定 Agent
PUT    /api/agents/{id}      - 更新 Agent
DELETE /api/agents/{id}      - 删除 Agent
```

#### LLM 配置接口

```
GET    /api/llm/configs      - 获取所有 LLM 配置
POST   /api/llm/configs      - 创建新配置
PUT    /api/llm/configs/{id} - 更新配置
DELETE /api/llm/configs/{id} - 删除配置
```

#### 执行历史接口

```
GET    /api/history          - 获取执行历史
DELETE /api/history/{id}     - 删除历史记录
```

## 八、下一步

后端环境搭建完成后，继续阅读：

- [前端环境搭建](03-frontend-setup.md) - 了解前端项目的配置
- [工作流编辑器使用教程](04-workflow-editor.md) - 学习使用工作流编辑器
- [Agent 系统教程](05-agent-system.md) - 深入了解 Agent 系统
