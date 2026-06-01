# 4. 架构评审报告

## 4.1 架构模式识别

本项目采用 **分层单体架构（Layered Monolithic Architecture）**，后端基于 FastAPI，前端基于 Vue 3 + Pinia。

### 后端分层

```
API 路由层 (api/)
    ↓
服务层 (services/)
    ↓
核心引擎层 (core/)  ←  全局单例模式
    ↓
数据模型层 (models/)
    ↓
数据库 (SQLite)
```

### 前端分层

```
视图层 (views/)
    ↓
状态管理层 (stores/) + API 调用层 (api/)
    ↓
后端 REST API
```

---

## 4.2 循环依赖分析

### 后端循环依赖：未发现

依赖关系为单向流动：
- `api/` → `services/` → `core/` → `config`
- `api/` → `services/` → `models/`
- `core/workflow_engine.py` → `core/agent_engine.py` → `core/llm_manager.py` → `config`

### 前端循环依赖：未发现

- `views/` → `stores/` → `api/`
- `views/` → `api/`（部分视图直接调用 API，跳过 Store）

**结论：当前无循环依赖，但存在跨层调用问题（见 4.4）。**

---

## 4.3 大文件 / "上帝对象" 分析

### 超过 200 行的文件

| 文件 | 行数 | 是否为上帝对象 |
|------|------|---------------|
| `backend/app/core/workflow_engine.py` | 265 | 是 - 承担了图形构建、拓扑排序、节点执行、工作流编排等多项职责 |
| `backend/app/core/agent_engine.py` | 206 | 边界 - 包含 4 个类（Agent, LLMAgent, ToolAgent, CompositeAgent）+ 引擎 + 注册表 |

### `workflow_engine.py` 职责分析

该文件 265 行，包含以下职责：
1. **类型定义**：NodeType, ExecutionMode 枚举（第 8-23 行）
2. **数据模型**：NodeDefinition, EdgeDefinition, WorkflowDefinition, NodeResult, WorkflowResult（第 26-64 行）
3. **图算法**：`_build_graph`, `_build_reverse_graph`, `_get_execution_order`（第 77-112 行）
4. **节点执行**：`_execute_node` 方法含 6 种节点类型的分支处理（第 114-193 行）
5. **工作流编排**：`execute_workflow` 方法（第 195-261 行）
6. **全局单例**：`workflow_engine = WorkflowEngine()`（第 265 行）

### `agent_engine.py` 职责分析

该文件 206 行，包含以下职责：
1. **类型定义**：AgentType 枚举、AgentConfig 模型（第 7-22 行）
2. **结果模型**：AgentResult（第 24-29 行）
3. **基类**：Agent（第 31-50 行）
4. **三种 Agent 实现**：LLMAgent, ToolAgent, CompositeAgent（第 52-152 行）
5. **注册表**：_AGENT_REGISTRY 字典（第 155-159 行）
6. **引擎**：AgentEngine 类（第 161-203 行）
7. **全局单例**：agent_engine = AgentEngine()`（第 206 行）

**结论：`workflow_engine.py` 是明显的上帝对象，需要拆分。`agent_engine.py` 处于边界，建议拆分但优先级较低。**

---

## 4.4 分层清晰度与跨层调用

### 问题 1：prompts.py API 直接操作数据库（跳过 Service 层）

**位置：** `backend/app/api/prompts.py:9-71`

`prompts.py` 的所有路由直接调用 `db.query(PromptTemplate)` 进行 CRUD 操作，完全没有经过 Service 层。而 `workflows.py`、`agents.py`、`llm.py` 都正确地使用了 Service 层。

```python
# prompts.py 直接操作数据库 —— 违反分层原则
@router.post("/", response_model=PromptResponse)
def create_prompt(prompt: PromptCreate, db: Session = Depends(get_db)):
    db_prompt = PromptTemplate(...)
    db.add(db_prompt)
    db.commit()
    db.refresh(db_prompt)
    return db_prompt
```

### 问题 2：history.py API 直接操作数据库（跳过 Service 层）

**位置：** `backend/app/api/history.py:10-40`

与 prompts.py 相同的问题，所有路由直接操作数据库，没有对应的 Service 类。

### 问题 3：API 层的 list 路由绕过 Service 的 count 查询

**位置：**
- `backend/app/api/workflows.py:19`: `total = len(service.list_workflows(skip=0, limit=10000))`
- `backend/app/api/agents.py:18`: `total = len(service.list_agents(skip=0, limit=10000))`
- `backend/app/api/llm.py:25`: `total = len(service.list_configs(skip=0, limit=10000))`

API 层使用 `limit=10000` 的 hack 获取 total，而不是通过 Service 提供 count 方法或使用 `db.query().count()`。

### 问题 4：前端视图层跳过 Store 直接调用 API

**位置：**
- `frontend/src/views/AgentView.vue:49, 68-75, 91-105, 107-116`：直接使用 axios
- `frontend/src/views/LLMView.vue:52, 73-79, 96-110, 112-121`：直接使用 axios
- `frontend/src/views/HistoryView.vue:26, 49-55, 58-66`：直接使用 axios

这些视图组件直接使用 `axios.get/post/put/delete` 而非通过已定义的 API 模块和 Store，导致：
- Store 中定义的 `useAgentStore`、`useWorkflowStore`、`useLlmStore` 实际上未被使用
- 数据在 Store 和 View 之间不同步
- 错误处理逻辑分散且不一致

### 问题 5：全局单例模式的隐患

**位置：**
- `backend/app/core/agent_engine.py:206`: `agent_engine = AgentEngine()`
- `backend/app/core/llm_manager.py:96`: `llm_manager = LLMManager()`
- `backend/app/core/workflow_engine.py:265`: `workflow_engine = WorkflowEngine()`

所有核心引擎都使用模块级全局单例。问题：
1. **不可测试**：无法在单元测试中替换为 mock
2. **状态共享**：`AgentEngine.agents` 字典在所有请求间共享，可能产生并发问题
3. **启动依赖**：模块导入时就创建实例，如果配置未加载会出问题

---

## 4.5 依赖关系图（Mermaid）

```mermaid
graph TD
    subgraph "前端 (Vue 3 + Pinia)"
        VIEWS["views/<br/>HomeView | WorkflowView<br/>AgentView | LLMView<br/>HistoryView"]
        STORES["stores/<br/>agent.ts | workflow.ts | llm.ts"]
        API_FE["api/<br/>agent.ts | workflow.ts<br/>llm.ts | history.ts"]
        ROUTER["router.ts"]
        APP["App.vue"]
    end

    subgraph "后端 (FastAPI)"
        subgraph "API 路由层"
            API_BE["api/<br/>workflows.py | agents.py<br/>llm.py | prompts.py<br/>history.py"]
        end

        subgraph "服务层"
            SVC["services/<br/>workflow_service.py<br/>agent_service.py<br/>llm_service.py"]
        end

        subgraph "核心引擎层"
            WE["core/workflow_engine.py<br/>(WorkflowEngine)"]
            AE["core/agent_engine.py<br/>(AgentEngine)"]
            LM["core/llm_manager.py<br/>(LLMManager)"]
        end

        subgraph "数据层"
            MDL["models/<br/>workflow.py | agent.py<br/>llm.py | history.py<br/>prompt.py | database.py"]
            SCH["schemas/<br/>workflow.py | agent.py<br/>llm.py | history.py<br/>prompt.py"]
        end

        CFG["config.py"]
        UTILS["utils/<br/>logger.py | helpers.py"]
        MAIN["main.py"]
    end

    APP --> ROUTER
    APP --> VIEWS
    VIEWS -->|"直接 axios (违规)"| API_FE
    VIEWS -->|"正确路径"| STORES
    STORES --> API_FE
    API_FE -->|"HTTP"| API_BE

    MAIN --> API_BE
    API_BE --> SVC
    API_BE -->|"prompts/history 直接操作 (违规)"| MDL
    SVC --> MDL
    SVC --> SCH
    SVC --> WE
    SVC --> AE
    WE --> AE
    AE --> LM
    LM --> CFG
    WE --> CFG
    MDL --> CFG

    style VIEWS fill:#f9f,stroke:#333
    style STORES fill:#bbf,stroke:#333
    style API_FE fill:#bfb,stroke:#333
    style API_BE fill:#fbf,stroke:#333
    style SVC fill:#ff9,stroke:#333
    style WE fill:#f99,stroke:#333
    style AE fill:#f99,stroke:#333
    style LM fill:#f99,stroke:#333
```

---

## 4.6 其他架构问题

### 4.6.1 缺少依赖注入框架

所有 Service 在路由函数中手动实例化：

```python
# api/workflows.py:18
service = WorkflowService(db)
```

没有使用 FastAPI 的依赖注入机制（Depends）来管理 Service 生命周期，导致：
- 无法轻松替换 Service 实现（如测试时用 mock）
- 代码重复（每个路由都要写 `service = XxxService(db)`）

### 4.6.2 缺少统一的错误处理中间件

每个 API 路由各自处理错误，没有全局异常处理器：

```python
# 各路由重复的错误处理
try:
    result = await service.execute_agent(agent_id, "")
    return {...}
except ValueError as e:
    raise HTTPException(status_code=404, detail=str(e))
```

### 4.6.3 缺少数据库迁移机制

项目使用 SQLAlchemy 的 `Base.metadata.create_all(bind=engine)` 自动建表（`main.py:15`），没有使用 Alembic 等迁移工具。随着 schema 变更，无法平滑升级数据库。

### 4.6.4 LLMManager 的 mock 实现未标记为临时

**位置：** `backend/app/core/llm_manager.py:65-75`

```python
# TODO: 实现实际的 LLM 调用
# 目前返回模拟响应
return {
    "content": f"Mock response from {provider}/{model}",
    ...
}
```

TODO 注释存在但代码没有任何开关或标记来区分 mock 和真实调用，容易误认为系统已具备 LLM 能力。

---

## 4.7 重构路线图

### 低优先级（基础改进，可在日常开发中逐步完成）

| 编号 | 项目 | 描述 | 影响范围 |
|------|------|------|----------|
| L1 | 补充 PromptService 和 HistoryService | 为 prompts.py 和 history.py 创建对应的 Service 类，保持分层一致性 | 后端 API 层 |
| L2 | 统一 total 计算方式 | 将 `len(service.list_*(limit=10000))` 替换为 `db.query(Model).count()` | 后端 API 层 |
| L3 | 前端视图层使用 Store | 将 AgentView、LLMView、HistoryView 的直接 axios 调用改为使用对应的 Store | 前端视图层 |
| L4 | 补充 Alembic 数据库迁移 | 初始化 Alembic，将现有 schema 作为第一个迁移版本 | 后端数据层 |
| L5 | 标注 LLM mock 状态 | 在 llm_manager.py 的 mock 返回中添加明显标记，或使用环境变量控制 | 后端核心层 |

### 中优先级（提升可维护性，建议在迭代间隙完成）

| 编号 | 项目 | 描述 | 影响范围 |
|------|------|------|----------|
| M1 | 引入泛型 BaseCrudService | 消除三个 Service 的 CRUD 重复代码（见 3-code-duplication.md） | 后端服务层 |
| M2 | 引入 Service 依赖注入 | 使用 FastAPI 的 Depends 注入 Service，而非在每个路由中手动实例化 | 后端 API 层 |
| M3 | 添加全局异常处理中间件 | 创建 FastAPI exception handler，统一处理 ValueError → 404、通用异常 → 500 | 后端全局 |
| M4 | 前端 API 工厂函数 | 创建通用 createApi 工厂，消除四个 API 模块的重复代码 | 前端 API 层 |
| M5 | 替换全局单例为依赖注入 | 将 agent_engine、workflow_engine、llm_manager 改为通过依赖注入获取，提升可测试性 | 后端核心层 |

### 高优先级（架构改进，建议安排专项重构）

| 编号 | 项目 | 描述 | 影响范围 |
|------|------|------|----------|
| H1 | 拆分 workflow_engine.py | 将 265 行的上帝对象拆分为：types.py（类型定义）、graph.py（图算法）、node_executor.py（节点执行）、engine.py（编排） | 后端核心层 |
| H2 | 实现真实 LLM 调用 | 在 llm_manager.py 中实现 OpenAI/Anthropic SDK 调用，替换 mock 实现 | 后端核心层 |
| H3 | 前端 Store 统一管理 | 创建通用 useCrudStore composable，消除三个 Store 的重复模式；确保所有视图通过 Store 管理状态 | 前端全局 |

---

## 4.8 总体评价

**优势：**
- 分层结构清晰，主要模块职责分明
- 使用 Pydantic 进行数据验证，类型安全较好
- 前后端分离，API 设计规范
- 使用 loguru 进行日志管理，配置合理

**不足：**
- CRUD 代码重复严重，维护成本高
- `workflow_engine.py` 存在上帝对象问题
- 分层执行不一致（prompts/history 跳过 Service 层）
- 全局单例模式不利于测试和并发
- 核心功能（LLM 调用、工具 Agent）仍为 mock 实现

**成熟度评估：** 项目处于 **早期原型阶段**，基础架构搭建完成，但距离生产可用还需完成核心功能实现、代码去重、错误处理强化等工作。
