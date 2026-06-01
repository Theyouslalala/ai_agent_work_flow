# AI Agent 工作流平台 - 设计文档

## 项目概述

### 项目名称
AI Agent 工作流平台 (AI Agent Workflow Platform)

### 项目目标
搭建一个可视化拖拽的 AI Agent 工作流平台，支持多 Agent 协作，用于学习和研究 AI Agent 技术。

### 目标用户
- AI 开发者/研究人员
- 学习 AI Agent 技术的开发者
- 需要快速搭建和测试 Agent 工作流的研究人员

### 核心功能
1. **Agent 核心能力**：LLM 调用、Prompt 管理、工具调用
2. **工作流编辑器**：可视化拖拽、连线、配置节点属性
3. **多 Agent 协作模式**：顺序、并行、条件分支、循环反馈
4. **数据持久化**：管理工作流、Agent、历史记录

---

## 技术架构

### 整体架构

```
┌─────────────────────────────────────────────────────────────┐
│                      前端 (Vue 3 + Vite)                      │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐          │
│  │ 工作流编辑器 │  │  Agent 管理 │  │  系统设置   │          │
│  │  (vue-flow)  │  │             │  │             │          │
│  └─────────────┘  └─────────────┘  └─────────────┘          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    后端 API (FastAPI)                        │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐          │
│  │  工作流引擎  │  │  Agent 引擎 │  │  LLM 管理   │          │
│  │             │  │             │  │             │          │
│  └─────────────┘  └─────────────┘  └─────────────┘          │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐          │
│  │  数据持久化  │  │  任务调度   │  │  日志监控   │          │
│  │  (SQLite)   │  │             │  │             │          │
│  └─────────────┘  └─────────────┘  └─────────────┘          │
└─────────────────────────────────────────────────────────────┘
```

### 技术栈

#### 前端技术栈
- **框架**：Vue 3 + TypeScript
- **构建工具**：Vite
- **UI 组件库**：Element Plus
- **流程图编辑器**：vue-flow
- **状态管理**：Pinia
- **HTTP 客户端**：Axios
- **样式**：Tailwind CSS

#### 后端技术栈
- **框架**：FastAPI
- **ORM**：SQLAlchemy
- **数据库**：SQLite
- **深度学习**：PyTorch
- **LLM 集成**：LangChain
- **任务调度**：Celery (可选)
- **日志**：Loguru

#### 开发工具
- **版本控制**：Git
- **包管理**：npm (前端), conda (后端)
- **代码规范**：ESLint, Prettier, Black
- **测试**：Vitest (前端), pytest (后端)

---

## 模块设计

### 1. 工作流编辑器模块

#### 功能描述
提供可视化拖拽界面，让用户可以直观地创建和编辑 AI Agent 工作流。

#### 节点类型

| 节点类型 | 图标 | 功能 | 配置项 |
|---------|------|------|--------|
| Agent 节点 | 🤖 | 执行 AI 任务 | 模型选择、Prompt、工具 |
| 条件节点 | 🔀 | 分支判断 | 条件表达式 |
| 循环节点 | 🔄 | 循环执行 | 循环条件、最大次数 |
| 输入节点 | 📥 | 数据输入 | 输入类型、默认值 |
| 输出节点 | 📤 | 数据输出 | 输出格式 |
| 工具节点 | 🔧 | 调用外部工具 | 工具配置 |

#### 交互设计
- **拖拽**：从左侧工具栏拖拽节点到画布
- **连线**：从节点输出端口拖拽到另一个节点的输入端口
- **选中**：点击节点选中，显示属性面板
- **删除**：选中后按 Delete 键删除
- **缩放**：鼠标滚轮缩放画布
- **平移**：按住鼠标右键拖拽平移画布

### 2. Agent 引擎模块

#### 功能描述
管理 Agent 的生命周期，封装 LLM 调用，处理工具调用和上下文管理。

#### Agent 类型

```python
class AgentType(Enum):
    LLM = "llm"           # 基于大语言模型
    TOOL = "tool"         # 调用外部工具
    COMPOSITE = "composite"  # 组合多个 Agent
```

#### Agent 配置

```python
class AgentConfig:
    name: str                    # Agent 名称
    type: AgentType              # Agent 类型
    model: str                   # 使用的模型
    system_prompt: str           # 系统提示词
    tools: List[str]             # 可用工具列表
    max_iterations: int          # 最大迭代次数
    temperature: float           # 温度参数
```

### 3. 工作流引擎模块

#### 功能描述
解析工作流定义，调度执行节点，管理执行状态。

#### 执行模式

```python
class ExecutionMode(Enum):
    SEQUENTIAL = "sequential"    # 顺序执行
    PARALLEL = "parallel"        # 并行执行
    CONDITIONAL = "conditional"  # 条件分支
    LOOP = "loop"                # 循环反馈
```

#### 执行流程

```
开始
  │
  ▼
解析工作流定义
  │
  ▼
构建执行图
  │
  ▼
确定执行顺序
  │
  ▼
执行节点 ──────────────────────┐
  │                            │
  ├─ 顺序执行：一个接一个       │
  ├─ 并行执行：同时执行         │
  ├─ 条件分支：根据条件选择路径  │
  └─ 循环反馈：循环执行         │
  │                            │
  ▼                            │
检查是否完成 ◄──────────────────┘
  │
  ├─ 否 → 继续执行
  │
  ▼
是
  │
  ▼
返回结果
  │
  ▼
结束
```

### 4. LLM 管理模块

#### 功能描述
管理多个 LLM 提供商，处理 API Key，管理 Prompt 模板。

#### 支持的 LLM 提供商

| 提供商 | 模型 | 特点 |
|--------|------|------|
| OpenAI | GPT-4, GPT-3.5 | 功能强大，生态丰富 |
| Anthropic | Claude | 长上下文，安全性高 |
| 本地模型 | Llama, ChatGLM | 私有部署，无 API 费用 |

#### Prompt 模板管理

```python
class PromptTemplate:
    name: str                    # 模板名称
    description: str             # 模板描述
    template: str                # 模板内容
    variables: List[str]         # 变量列表
    category: str                # 分类
```

### 5. 数据持久化模块

#### 功能描述
存储工作流、Agent 配置、执行历史等数据。

#### 数据库表设计

```sql
-- 工作流表
CREATE TABLE workflows (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    definition JSON,           -- 工作流定义（节点和连线）
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

-- Agent 配置表
CREATE TABLE agents (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    type TEXT NOT NULL,
    config JSON,               -- Agent 配置
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

-- 执行历史表
CREATE TABLE execution_history (
    id INTEGER PRIMARY KEY,
    workflow_id INTEGER,
    status TEXT,               -- running, completed, failed
    input JSON,
    output JSON,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    FOREIGN KEY (workflow_id) REFERENCES workflows(id)
);

-- LLM 配置表
CREATE TABLE llm_configs (
    id INTEGER PRIMARY KEY,
    provider TEXT NOT NULL,
    model TEXT NOT NULL,
    api_key TEXT,
    config JSON,
    created_at TIMESTAMP
);

-- Prompt 模板表
CREATE TABLE prompt_templates (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    template TEXT NOT NULL,
    variables JSON,
    category TEXT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);
```

---

## API 设计

### RESTful API 端点

#### 工作流管理

```
GET    /api/workflows          # 获取所有工作流
POST   /api/workflows          # 创建工作流
GET    /api/workflows/{id}     # 获取单个工作流
PUT    /api/workflows/{id}     # 更新工作流
DELETE /api/workflows/{id}     # 删除工作流
POST   /api/workflows/{id}/execute  # 执行工作流
```

#### Agent 管理

```
GET    /api/agents             # 获取所有 Agent
POST   /api/agents             # 创建 Agent
GET    /api/agents/{id}        # 获取单个 Agent
PUT    /api/agents/{id}        # 更新 Agent
DELETE /api/agents/{id}        # 删除 Agent
```

#### LLM 管理

```
GET    /api/llm/configs        # 获取 LLM 配置
POST   /api/llm/configs        # 添加 LLM 配置
PUT    /api/llm/configs/{id}   # 更新 LLM 配置
DELETE /api/llm/configs/{id}   # 删除 LLM 配置
POST   /api/llm/chat           # 调用 LLM
```

#### Prompt 模板管理

```
GET    /api/prompts            # 获取所有模板
POST   /api/prompts            # 创建模板
GET    /api/prompts/{id}       # 获取单个模板
PUT    /api/prompts/{id}       # 更新模板
DELETE /api/prompts/{id}       # 删除模板
```

#### 执行历史

```
GET    /api/history            # 获取执行历史
GET    /api/history/{id}       # 获取单次执行详情
DELETE /api/history/{id}       # 删除执行记录
```

---

## 项目结构

```
ai_agent_workflow/
├── frontend/                  # 前端项目
│   ├── src/
│   │   ├── components/        # Vue 组件
│   │   │   ├── WorkflowEditor/  # 工作流编辑器
│   │   │   ├── AgentManager/    # Agent 管理
│   │   │   ├── LLMConfig/       # LLM 配置
│   │   │   └── common/          # 通用组件
│   │   ├── views/             # 页面视图
│   │   ├── stores/            # Pinia 状态管理
│   │   ├── api/               # API 调用
│   │   ├── utils/             # 工具函数
│   │   ├── types/             # TypeScript 类型
│   │   └── assets/            # 静态资源
│   ├── package.json
│   └── vite.config.ts
│
├── backend/                   # 后端项目
│   ├── app/
│   │   ├── api/               # API 路由
│   │   │   ├── workflows.py
│   │   │   ├── agents.py
│   │   │   ├── llm.py
│   │   │   └── prompts.py
│   │   ├── core/              # 核心模块
│   │   │   ├── workflow_engine.py
│   │   │   ├── agent_engine.py
│   │   │   └── llm_manager.py
│   │   ├── models/            # 数据库模型
│   │   ├── schemas/           # Pydantic 模型
│   │   ├── services/          # 业务逻辑
│   │   └── utils/             # 工具函数
│   ├── requirements.txt
│   └── main.py
│
├── docs/                      # 文档
│   ├── superpowers/
│   │   └── specs/             # 设计文档
│   ├── tutorials/             # 教程
│   └── api/                   # API 文档
│
├── tests/                     # 测试
│   ├── frontend/
│   └── backend/
│
├── .gitignore
├── README.md
└── CLAUDE.md
```

---

## 学习路径

### 阶段 1：环境搭建 (1-2 天)

1. **安装基础工具**
   - 安装 Git
   - 安装 Anaconda
   - 安装 Node.js
   - 安装 VS Code

2. **创建项目结构**
   - 初始化 Git 仓库
   - 创建前端项目
   - 创建后端项目
   - 配置开发环境

### 阶段 2：后端开发 (3-5 天)

1. **FastAPI 基础**
   - 学习 FastAPI 框架
   - 创建第一个 API
   - 学习请求和响应处理

2. **数据库设计**
   - 学习 SQLAlchemy
   - 创建数据库模型
   - 实现 CRUD 操作

3. **Agent 引擎**
   - 学习 LangChain
   - 实现 LLM 调用
   - 实现工具调用

4. **工作流引擎**
   - 设计工作流数据结构
   - 实现工作流解析
   - 实现执行调度

### 阶段 3：前端开发 (3-5 天)

1. **Vue 3 基础**
   - 学习 Vue 3 核心概念
   - 学习 Composition API
   - 学习 TypeScript 基础

2. **工作流编辑器**
   - 学习 vue-flow
   - 实现节点拖拽
   - 实现连线功能
   - 实现属性面板

3. **页面开发**
   - 实现 Agent 管理页面
   - 实现 LLM 配置页面
   - 实现执行历史页面

### 阶段 4：集成测试 (2-3 天)

1. **前后端联调**
   - 配置 API 代理
   - 测试 API 调用
   - 处理跨域问题

2. **功能测试**
   - 测试工作流创建
   - 测试 Agent 执行
   - 测试多 Agent 协作

3. **性能优化**
   - 优化 API 响应时间
   - 优化前端渲染性能
   - 优化数据库查询

### 阶段 5：部署上线 (1-2 天)

1. **打包构建**
   - 前端打包
   - 后端打包
   - Docker 容器化

2. **部署到服务器**
   - 配置服务器环境
   - 部署应用
   - 配置域名和 SSL

---

## 配置说明

### 环境变量

```bash
# 后端配置
DATABASE_URL=sqlite:///./data/database.db
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
SECRET_KEY=your_secret_key

# 前端配置
VITE_API_BASE_URL=http://localhost:8000
```

### 配置文件

```python
# config.py
from pydantic import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite:///./data/database.db"
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    secret_key: str = "your-secret-key"
    
    class Config:
        env_file = ".env"
```

---

## 测试策略

### 单元测试

```python
# 测试 Agent 引擎
def test_agent_execute():
    agent = Agent(config)
    result = agent.execute("Hello")
    assert result is not None
    assert result.status == "success"
```

### 集成测试

```python
# 测试工作流执行
def test_workflow_execute():
    workflow = load_workflow("test_workflow.json")
    result = workflow_engine.execute(workflow)
    assert result.status == "completed"
```

### 端到端测试

```javascript
// 测试前端工作流编辑器
test('create workflow', async () => {
  await page.goto('/workflow/new')
  await page.dragNode('agent-node', { x: 100, y: 100 })
  await page.connectNodes('node1', 'node2')
  await page.saveWorkflow()
  expect(await page.isSuccess()).toBe(true)
})
```

---

## 错误处理

### 错误类型

```python
class WorkflowError(Exception):
    """工作流执行错误"""
    pass

class AgentError(Exception):
    """Agent 执行错误"""
    pass

class LLMError(Exception):
    """LLM 调用错误"""
    pass
```

### 错误处理策略

1. **重试机制**：LLM 调用失败时自动重试
2. **超时处理**：设置合理的超时时间
3. **降级处理**：主模型不可用时切换备用模型
4. **错误日志**：记录详细错误信息便于调试

---

## 安全考虑

1. **API Key 安全**：使用环境变量存储，不提交到 Git
2. **输入验证**：验证所有用户输入
3. **SQL 注入防护**：使用 ORM 避免 SQL 注入
4. **XSS 防护**：前端使用 Vue 的模板语法自动转义
5. **CORS 配置**：限制允许的来源

---

## 性能优化

1. **前端优化**
   - 使用虚拟滚动处理大量节点
   - 懒加载组件
   - 使用 Web Worker 处理复杂计算

2. **后端优化**
   - 使用连接池管理数据库连接
   - 缓存常用数据
   - 异步处理长时间任务

3. **数据库优化**
   - 添加索引
   - 优化查询语句
   - 定期清理历史数据

---

## 未来扩展

1. **支持更多 LLM**：添加更多 LLM 提供商
2. **插件系统**：支持自定义节点类型
3. **协作功能**：多人实时协作编辑
4. **版本控制**：工作流版本管理
5. **监控告警**：执行状态监控和告警
6. **市场功能**：分享和下载工作流模板

---

## 参考资源

1. **FastAPI 文档**：https://fastapi.tiangolo.com/
2. **Vue 3 文档**：https://vuejs.org/
3. **vue-flow 文档**：https://vueflow.dev/
4. **LangChain 文档**：https://langchain.com/
5. **SQLAlchemy 文档**：https://www.sqlalchemy.org/
6. **PyTorch 文档**：https://pytorch.org/

---

## 总结

本设计文档详细描述了 AI Agent 工作流平台的架构、模块设计、API 设计、项目结构、学习路径等内容。通过这个平台，你可以学习到：

1. **全栈开发**：前后端分离架构
2. **AI 应用开发**：LLM 集成、Agent 设计
3. **可视化开发**：流程图编辑器实现
4. **数据库设计**：关系型数据库设计
5. **API 设计**：RESTful API 设计
6. **项目管理**：Git 版本控制、项目结构组织

按照学习路径，你可以从零开始搭建这个平台，逐步掌握相关技术。
