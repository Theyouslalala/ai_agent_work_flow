# AI Agent Workflow Platform

一个可视化的 AI Agent 工作流编排平台，让你通过拖拽方式设计、构建和执行 AI Agent 工作流。

## 项目简介

本项目是一个全栈 Web 应用，提供了可视化的流程编辑器，让用户能够以图形化的方式编排多个 AI Agent 的协作流程。无论你是 AI 开发者还是普通用户，都可以通过简单的拖拽操作来创建复杂的 AI 工作流。

## 功能特性

- **可视化工作流编辑器** - 基于 vue-flow 的拖拽式流程设计器，支持多种节点类型
- **多类型 Agent 支持** - 支持 LLM Agent、工具 Agent、组合 Agent 等多种类型
- **多协作模式** - 支持顺序执行、并行执行、条件分支、循环等执行模式
- **LLM 集成** - 支持 OpenAI、Anthropic 等主流大语言模型提供商
- **数据持久化** - 使用 SQLite 数据库保存工作流、Agent 配置和执行历史
- **执行历史记录** - 完整记录每次工作流执行的状态和结果
- **Prompt 模板管理** - 支持创建和管理提示词模板

## 技术栈

### 前端

| 技术 | 说明 |
|------|------|
| Vue 3 | 渐进式 JavaScript 框架 |
| TypeScript | JavaScript 的超集，提供类型安全 |
| Vite | 下一代前端构建工具 |
| vue-flow | 基于 Vue 的流程图编辑器 |
| Element Plus | Vue 3 UI 组件库 |
| Pinia | Vue 状态管理库 |
| Tailwind CSS | 实用优先的 CSS 框架 |
| Axios | HTTP 请求库 |

### 后端

| 技术 | 说明 |
|------|------|
| FastAPI | 高性能 Python Web 框架 |
| SQLAlchemy | Python ORM 框架 |
| SQLite | 轻量级嵌入式数据库 |
| LangChain | LLM 应用开发框架 |
| Pydantic | 数据验证库 |
| Uvicorn | ASGI 服务器 |
| Loguru | 日志库 |

## 快速开始

### 环境要求

- **Git** - 版本控制工具
- **Anaconda** 或 **Miniconda** - Python 环境管理
- **Node.js** >= 18.0 - 前端运行环境
- **npm** >= 9.0 - 包管理器

### 1. 克隆项目

```bash
git clone https://github.com/your-username/ai_agent_work_flow.git
cd ai_agent_work_flow
```

### 2. 后端环境配置

```bash
# 进入后端目录
cd backend

# 创建 conda 环境
conda create -n ai-agent python=3.11 -y

# 激活环境
conda activate ai-agent

# 安装依赖
pip install -r requirements.txt

# 复制环境变量配置文件
cp .env.example .env

# 编辑 .env 文件，填入你的 API Key
# OPENAI_API_KEY=sk-xxx
# ANTHROPIC_API_KEY=sk-ant-xxx
# SECRET_KEY=your_secret_key
```

### 3. 前端环境配置

```bash
# 进入前端目录（如果在后端目录，先返回项目根目录）
cd ../frontend

# 安装依赖
npm install
```

### 4. 启动应用

**启动后端**（在一个终端中）：

```bash
cd backend
conda activate ai-agent
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**启动前端**（在另一个终端中）：

```bash
cd frontend
npm run dev
```

### 5. 访问应用

打开浏览器访问：**http://localhost:5173**

## 项目结构

```
ai_agent_work_flow/
├── backend/                    # 后端项目
│   ├── app/
│   │   ├── api/                # API 路由
│   │   │   ├── agents.py       # Agent 相关接口
│   │   │   ├── workflows.py    # 工作流相关接口
│   │   │   ├── llm.py          # LLM 配置接口
│   │   │   ├── prompts.py      # Prompt 模板接口
│   │   │   └── history.py      # 执行历史接口
│   │   ├── core/               # 核心引擎
│   │   │   ├── agent_engine.py # Agent 执行引擎
│   │   │   ├── workflow_engine.py # 工作流执行引擎
│   │   │   └── llm_manager.py  # LLM 调用管理
│   │   ├── models/             # 数据库模型
│   │   ├── schemas/            # Pydantic 数据模型
│   │   ├── services/           # 业务逻辑层
│   │   ├── config.py           # 配置文件
│   │   └── main.py             # 应用入口
│   ├── tests/                  # 测试文件
│   ├── requirements.txt        # Python 依赖
│   └── .env.example            # 环境变量模板
├── frontend/                   # 前端项目
│   ├── src/
│   │   ├── api/                # API 请求封装
│   │   ├── assets/             # 静态资源
│   │   ├── components/         # 公共组件
│   │   ├── stores/             # Pinia 状态管理
│   │   ├── views/              # 页面视图
│   │   │   ├── HomeView.vue    # 首页
│   │   │   ├── WorkflowView.vue # 工作流编辑器
│   │   │   ├── AgentView.vue   # Agent 管理
│   │   │   ├── LLMView.vue     # LLM 配置
│   │   │   └── HistoryView.vue # 执行历史
│   │   ├── router.ts           # 路由配置
│   │   ├── App.vue             # 根组件
│   │   └── main.ts             # 入口文件
│   ├── package.json            # 前端依赖
│   └── vite.config.ts          # Vite 配置
├── docs/                       # 文档目录
│   └── tutorials/              # 教程文档
└── README.md                   # 项目说明
```

## 教程文档

如果你是新手，建议按顺序阅读以下教程：

1. [快速入门指南](docs/tutorials/01-getting-started.md) - 从零开始搭建开发环境
2. [后端环境搭建](docs/tutorials/02-backend-setup.md) - 后端项目的详细配置说明
3. [前端环境搭建](docs/tutorials/03-frontend-setup.md) - 前端项目的详细配置说明
4. [工作流编辑器使用教程](docs/tutorials/04-workflow-editor.md) - 学习使用可视化编辑器
5. [Agent 系统教程](docs/tutorials/05-agent-system.md) - 了解 Agent 的创建和管理
6. [LLM 集成教程](docs/tutorials/06-llm-integration.md) - 配置和使用大语言模型

## API 接口说明

后端启动后，访问 **http://localhost:8000/docs** 可查看完整的 Swagger API 文档。

主要接口：

| 接口前缀 | 说明 |
|---------|------|
| `/api/workflows` | 工作流的增删改查和执行 |
| `/api/agents` | Agent 的增删改查 |
| `/api/llm` | LLM 配置管理 |
| `/api/prompts` | Prompt 模板管理 |
| `/api/history` | 执行历史查询 |

## 常见问题

### Q: 后端启动报错怎么办？

A: 确认以下几点：
1. 已激活 conda 环境：`conda activate ai-agent`
2. 已安装所有依赖：`pip install -r requirements.txt`
3. 已正确配置 `.env` 文件

### Q: 前端页面无法加载数据？

A: 确认后端服务已启动在 `localhost:8000`，前端会自动将 `/api` 请求代理到后端。

### Q: 如何获取 API Key？

A: 访问以下网站注册并获取：
- OpenAI: https://platform.openai.com/api-keys
- Anthropic: https://console.anthropic.com/

## 开发许可

本项目采用 [MIT License](LICENSE) 开源许可证。
