# 5. 错误处理审计报告

## 5.1 审计范围

扫描 `backend/app/` 下所有 Python 文件和 `frontend/src/` 下所有 Vue/TS 文件，检查以下问题：
- 异步操作缺少 try-catch
- 空的 catch 块
- 抛出字符串而非 Error 对象
- 错误日志中包含敏感信息
- 关键路径缺少日志记录

---

## 5.2 异步操作缺少 try-catch

### 问题 1：agent_service.py execute_agent 方法无异常捕获

**位置：** `backend/app/services/agent_service.py:72-96`

```python
async def execute_agent(self, agent_id: int, input_data: Any) -> Any:
    db_agent = self.get_agent(agent_id)
    if db_agent is None:
        raise ValueError(f"Agent {agent_id} not found")

    config_data = db_agent.config or {}
    try:
        agent_type = AgentType(db_agent.type)
    except ValueError:
        raise ValueError(f"Unknown agent type: {db_agent.type}")

    agent_config = AgentConfig(...)
    agent = agent_engine.create_agent(agent_config)
    result = await agent.execute(input_data)  # ← 无 try-catch
    return result
```

`agent.execute()` 是异步调用，可能抛出网络异常、超时、LLM API 异常等，但此处未捕获。异常会直接传播到 API 层，返回未格式化的 500 错误。

### 问题 2：workflow_service.py execute_workflow 方法无异常捕获

**位置：** `backend/app/services/workflow_service.py:72-82`

```python
async def execute_workflow(self, workflow_id: int, input_data: Any) -> Any:
    db_workflow = self.get_workflow(workflow_id)
    if db_workflow is None:
        raise ValueError(f"Workflow {workflow_id} not found")
    if db_workflow.definition is None:
        raise ValueError(f"Workflow {workflow_id} has no definition")

    workflow_engine.load_workflow(workflow_id, db_workflow.definition)
    result = await workflow_engine.execute_workflow(workflow_id, input_data)  # ← 无 try-catch
    return result
```

同上，`workflow_engine.execute_workflow()` 可能抛出各种异常（图循环、节点执行失败等），此处未捕获。

### 问题 3：llm_service.py chat 方法无异常捕获

**位置：** `backend/app/services/llm_service.py:63-79`

```python
async def chat(self, request: LLMChatRequest) -> Dict[str, Any]:
    db_config = (
        self.db.query(LLMConfig)
        .filter(LLMConfig.model == request.model)
        .first()
    )
    provider = db_config.provider if db_config else "openai"
    result = await llm_manager.chat(...)  # ← 无 try-catch
    return result
```

`llm_manager.chat()` 可能抛出 `ValueError`（provider 未配置、API key 缺失），此处未捕获。

### 问题 4：API 路由的 execute 端点只捕获 ValueError

**位置：**
- `backend/app/api/workflows.py:64-77`
- `backend/app/api/agents.py:59-71`

```python
@router.post("/{workflow_id}/execute")
async def execute_workflow(workflow_id: int, db: Session = Depends(get_db)):
    service = WorkflowService(db)
    try:
        result = await service.execute_workflow(workflow_id, {})
        return {...}
    except ValueError as e:  # ← 只捕获 ValueError
        raise HTTPException(status_code=404, detail=str(e))
```

只捕获了 `ValueError`，但实际可能抛出：
- `ConnectionError`：网络连接失败
- `TimeoutError`：LLM 调用超时
- `KeyError`/`TypeError`：配置解析错误
- 其他未预期的异常

这些未捕获的异常会导致 FastAPI 返回 generic 500 Internal Server Error。

### 问题 5：前端 Store 没有任何错误处理

**位置：**
- `frontend/src/stores/agent.ts:9-17, 19-27, 30-39, 42-49`
- `frontend/src/stores/workflow.ts:10-17, 20-27, 30-38, 41-52, 54-63`
- `frontend/src/stores/llm.ts:9-15, 18-26, 29-38, 41-48`

所有 Store 的异步函数只有 `try/finally`，没有 `catch`：

```typescript
async function fetchAgents() {
  loading.value = true
  try {
    const res = await agentApi.list()
    agents.value = res.data.items
  } finally {  // ← 没有 catch 块
    loading.value = false
  }
}
```

如果 API 调用失败（网络错误、4xx/5xx 响应），异常会静默传播到调用方（Vue 组件），导致：
- 无用户友好的错误提示
- loading 状态正确重置，但数据可能处于不一致状态
- 控制台可能显示未捕获的 Promise rejection

---

## 5.3 空的 Catch 块

### 问题 6：前端视图的 delete 操作空 catch 块

**位置：**
- `frontend/src/views/AgentView.vue:113-115`
- `frontend/src/views/LLMView.vue:118-120`
- `frontend/src/views/HistoryView.vue:64-66`

```typescript
const deleteAgent = async (id: number) => {
  try {
    await ElMessageBox.confirm('Delete this agent?', 'Confirm', { type: 'warning' })
    await axios.delete(`/api/agents/${id}`)
    ElMessage.success('Agent deleted')
    fetchAgents()
  } catch (err) {
    // user cancelled or error  ← 空 catch 块
  }
}
```

问题：用户取消确认弹窗和 API 删除失败都被静默吞掉。用户无法知道删除是否真的失败了。

**建议：** 区分用户取消和实际错误：

```typescript
const deleteAgent = async (id: number) => {
  try {
    await ElMessageBox.confirm('Delete this agent?', 'Confirm', { type: 'warning' })
  } catch {
    return // 用户取消，静默返回
  }
  try {
    await axios.delete(`/api/agents/${id}`)
    ElMessage.success('Agent deleted')
    fetchAgents()
  } catch (err) {
    ElMessage.error('Failed to delete agent')  // 实际错误需要提示
  }
}
```

---

## 5.4 抛出字符串而非 Error 对象

### 问题 7：agent_engine.py 使用 str(e) 丢失异常上下文

**位置：** `backend/app/core/agent_engine.py:93-98, 147-152`

```python
except Exception as e:
    logger.error(f"LLM Agent execution failed: {e}")
    return AgentResult(
        success=False,
        output=None,
        error=str(e),  # ← 只保留了异常消息字符串，丢失了类型和堆栈
    )
```

问题：
1. `str(e)` 丢失了原始异常的类型信息（是网络错误还是参数错误？）
2. `error` 字段是字符串，调用方无法根据异常类型做不同处理
3. 虽然 `logger.error` 记录了日志，但 `exc_info=True` 未设置，日志中没有堆栈信息

### 问题 8：workflow_engine.py 的节点执行异常处理

**位置：** `backend/app/core/workflow_engine.py:186-193`

```python
except Exception as e:
    logger.error(f"Node execution failed: {e}", exc_info=True)  # ← 这里有 exc_info，较好
    return NodeResult(
        node_id=node.id,
        success=False,
        output=None,
        error=str(e),  # ← 但 error 字段仍然只有字符串
    )
```

### 问题 9：服务层的 ValueError 使用字符串抛出

**位置：**
- `backend/app/services/agent_service.py:75`: `raise ValueError(f"Agent {agent_id} not found")`
- `backend/app/services/agent_service.py:81`: `raise ValueError(f"Unknown agent type: {db_agent.type}")`
- `backend/app/services/workflow_service.py:75`: `raise ValueError(f"Workflow {workflow_id} not found")`
- `backend/app/services/workflow_service.py:78`: `raise ValueError(f"Workflow {workflow_id} has no definition")`

虽然 Python 的 ValueError 是标准异常，但建议使用自定义异常类以便 API 层区分处理：

```python
class NotFoundError(Exception):
    def __init__(self, resource: str, resource_id: int):
        self.resource = resource
        self.resource_id = resource_id
        super().__init__(f"{resource} {resource_id} not found")

class InvalidConfigError(Exception):
    pass
```

---

## 5.5 敏感信息泄露风险

### 问题 10：LLM 配置 API 返回 API Key

**位置：** `backend/app/schemas/llm.py:17-24`

```python
class LLMConfigResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    provider: str
    model: str
    config: Optional[Dict[str, Any]] = None  # ← config 中可能包含 api_key
    created_at: datetime
```

`LLMConfigResponse` 没有显式排除 `api_key` 字段。虽然 `api_key` 未在 Response 中列出，但 `config` 是 `Dict[str, Any]]`，如果 config 中存储了敏感信息会直接返回。

更严重的是，`LLMConfig` 模型（`models/llm.py:11`）直接存储 API Key：

```python
api_key = Column(String(255), nullable=True)
```

API Key 以明文存储在数据库中，且在 `LLMConfigCreate`/`LLMConfigUpdate` Schema 中可直接传入。

### 问题 11：错误日志可能泄露敏感信息

**位置：** `backend/app/core/agent_engine.py:93`

```python
logger.error(f"LLM Agent execution failed: {e}")
```

如果 LLM API 返回的错误信息中包含 API Key（某些 API 的错误响应会包含请求详情），这些信息会被记录到日志文件。

**建议：** 在日志记录前对敏感信息进行脱敏：

```python
def sanitize_error(error_msg: str) -> str:
    """移除错误消息中的敏感信息"""
    import re
    # 移除 API Key 模式
    msg = re.sub(r'(api[_-]?key[=:\s]+)\S+', r'\1***', error_msg, flags=re.IGNORECASE)
    # 移除 Bearer token
    msg = re.sub(r'(Bearer\s+)\S+', r'\1***', msg, flags=re.IGNORECASE)
    return msg
```

### 问题 12：前端 LLMView 显示 API Key 输入但未做保护

**位置：** `frontend/src/views/LLMView.vue:39`

```html
<el-input v-model="form.api_key" type="password" show-password placeholder="Enter API key" />
```

虽然使用了 `type="password"`，但 `openEditDialog` 函数（第 89-93 行）将 API Key 设为空字符串，编辑时用户必须重新输入。这是好的安全实践。但 `submitForm` 仍然会将 API Key 明文发送到后端。

---

## 5.6 关键路径缺少日志记录

### 问题 13：Service 层 create/update/delete 操作无日志

**位置：**
- `backend/app/services/agent_service.py:19-36`（create_agent）
- `backend/app/services/agent_service.py:38-58`（update_agent）
- `backend/app/services/agent_service.py:60-70`（delete_agent）
- `backend/app/services/workflow_service.py:19-36`（create_workflow）
- `backend/app/services/workflow_service.py:38-58`（update_workflow）
- `backend/app/services/workflow_service.py:60-70`（delete_workflow）
- `backend/app/services/llm_service.py:18-31`（create_config）
- `backend/app/services/llm_service.py:34-49`（update_config）
- `backend/app/services/llm_service.py:51-61`（delete_config）

所有 CRUD 操作（除了 workflow_service.py 通过 import 了 logger 但未使用）都没有任何日志记录。对于数据变更操作，应该记录操作者、操作类型和操作对象。

**建议：**

```python
def create_agent(self, agent: AgentCreate) -> Agent:
    ...
    try:
        self.db.add(db_agent)
        self.db.commit()
        self.db.refresh(db_agent)
        logger.info(f"Agent created: id={db_agent.id}, name={db_agent.name}, type={db_agent.type}")
    except Exception:
        self.db.rollback()
        logger.error(f"Failed to create agent: {agent.name}", exc_info=True)
        raise
    return db_agent
```

### 问题 14：prompts.py 和 history.py 的数据库操作无日志

**位置：** `backend/app/api/prompts.py:22-34, 47-59, 63-71` 和 `backend/app/api/history.py:10-40`

这两个 API 文件直接操作数据库，且没有任何日志记录，也没有 try-catch。如果数据库操作失败，会直接抛出未处理的异常。

### 问题 15：workflow_engine.py 工作流执行无开始/结束日志

**位置：** `backend/app/core/workflow_engine.py:195-261`

`execute_workflow` 方法没有记录工作流执行的开始和结束。对于长时间运行的工作流，缺少执行进度日志会导致问题排查困难。

```python
async def execute_workflow(self, workflow_id: int, input_data: Any) -> WorkflowResult:
    # ← 缺少: logger.info(f"Starting workflow {workflow_id}")
    ...
    for node_id in execution_order:
        ...
        result = await self._execute_node(node, node_input)
        # ← 缺少: logger.debug(f"Node {node_id} completed: success={result.success}")
        ...
    # ← 缺少: logger.info(f"Workflow {workflow_id} completed: success={...}")
```

### 问题 16：前端 API 调用无统一错误日志

前端所有 API 调用（直接 axios 或通过 Store）都没有将错误信息记录到控制台或远程日志服务。在生产环境中，前端错误将完全不可见。

---

## 5.7 其他错误处理问题

### 问题 17：database.py get_db 缺少异常处理

**位置：** `backend/app/models/database.py:13-18`

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

虽然有 `finally` 确保连接关闭，但没有处理数据库连接失败的情况。如果 `SessionLocal()` 本身抛出异常（如数据库文件不可访问），异常会直接传播。

### 问题 18：main.py lifespan 缺少异常处理

**位置：** `backend/app/main.py:12-17`

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    os.makedirs("data", exist_ok=True)
    Base.metadata.create_all(bind=engine)  # ← 如果数据库锁定或损坏会抛异常
    yield
    # 关闭时清理
```

数据库初始化失败会导致应用启动失败，但没有友好的错误提示。

### 问题 19：workflow_engine.py 拓扑排序的递归深度问题

**位置：** `backend/app/core/workflow_engine.py:91-112`

```python
def _get_execution_order(self, graph: Dict[str, List[str]]) -> List[str]:
    visited: Set[str] = set()
    in_stack: Set[str] = set()
    order: List[str] = []

    def dfs(node: str):
        if node in in_stack:
            raise ValueError(f"工作流中存在循环: 节点 {node}")
        if node in visited:
            return
        in_stack.add(node)
        for neighbor in graph.get(node, []):
            dfs(neighbor)  # ← 递归调用，对大型工作流可能溢出
        ...
```

对于节点数量很大的工作流，递归的 DFS 可能导致 Python 的递归深度限制（默认 1000）。建议改为迭代实现。

---

## 5.8 错误处理汇总表

| 编号 | 类型 | 位置 | 严重程度 | 描述 |
|------|------|------|----------|------|
| 1 | 缺少 try-catch | services/agent_service.py:72-96 | 高 | execute_agent 异步操作无异常捕获 |
| 2 | 缺少 try-catch | services/workflow_service.py:72-82 | 高 | execute_workflow 异步操作无异常捕获 |
| 3 | 缺少 try-catch | services/llm_service.py:63-79 | 中 | chat 方法无异常捕获 |
| 4 | 不完整 catch | api/workflows.py:64-77, agents.py:59-71 | 高 | execute 端点只捕获 ValueError |
| 5 | 无 catch | stores/agent.ts, workflow.ts, llm.ts | 高 | 前端 Store 无任何错误处理 |
| 6 | 空 catch | AgentView.vue:113, LLMView.vue:118, HistoryView.vue:64 | 中 | delete 操作静默吞掉所有错误 |
| 7 | 信息丢失 | core/agent_engine.py:93-98 | 中 | str(e) 丢失异常类型和堆栈 |
| 8 | 信息丢失 | core/workflow_engine.py:186-193 | 低 | error 字段只有字符串 |
| 9 | 设计问题 | services/agent_service.py:75,81 | 低 | ValueError 不利于 API 层区分处理 |
| 10 | 敏感信息 | schemas/llm.py:17-24, models/llm.py:11 | 高 | API Key 明文存储和返回 |
| 11 | 敏感信息 | core/agent_engine.py:93 | 中 | 错误日志可能泄露 API Key |
| 12 | 前端保护 | views/LLMView.vue:39 | 低 | API Key 传输未加密（依赖 HTTPS） |
| 13 | 缺少日志 | services/*_service.py 所有 CRUD | 中 | 数据变更操作无审计日志 |
| 14 | 缺少日志+catch | api/prompts.py, api/history.py | 高 | 数据库操作无日志无异常处理 |
| 15 | 缺少日志 | core/workflow_engine.py:195-261 | 中 | 工作流执行无开始/结束日志 |
| 16 | 缺少日志 | frontend/src/* | 低 | 前端无统一错误日志机制 |
| 17 | 缺少异常处理 | models/database.py:13-18 | 低 | get_db 未处理连接失败 |
| 18 | 缺少异常处理 | main.py:12-17 | 低 | 数据库初始化失败无友好提示 |
| 19 | 递归风险 | core/workflow_engine.py:97-107 | 低 | 大型工作流可能触发递归深度限制 |

---

## 5.9 按严重程度分类

### 高严重程度（需立即修复）

1. **Service 层异步操作缺少 try-catch**（问题 1, 2, 3, 4）：生产环境中 LLM 调用失败会导致未处理的 500 错误
2. **前端 Store 无错误处理**（问题 5）：API 失败时用户无反馈，可能导致界面卡死在 loading 状态
3. **API Key 明文存储**（问题 10）：安全风险，数据库泄露即暴露所有 API Key
4. **prompts/history API 无异常处理**（问题 14）：数据库错误直接暴露给客户端

### 中严重程度（建议尽快修复）

5. **空 catch 块**（问题 6）：用户无法感知删除失败
6. **异常信息丢失**（问题 7）：调试困难，无法区分错误类型
7. **敏感信息可能泄露到日志**（问题 11）
8. **CRUD 操作缺少审计日志**（问题 13）
9. **工作流执行缺少进度日志**（问题 15）

### 低严重程度（可在后续迭代中修复）

10. **ValueError 不利于区分处理**（问题 9）
11. **前端无统一错误日志**（问题 16）
12. **数据库连接失败处理**（问题 17, 18）
13. **递归深度风险**（问题 19）

---

## 5.10 修复建议优先级

### 立即行动

```python
# 1. 为 Service 层异步方法添加统一异常处理
async def execute_agent(self, agent_id: int, input_data: Any) -> Any:
    try:
        ...existing code...
    except ValueError:
        raise  # 业务异常直接抛出
    except Exception as e:
        logger.error(f"Agent execution failed: agent_id={agent_id}, error={e}", exc_info=True)
        raise RuntimeError(f"Agent execution failed: {str(e)}") from e
```

```python
# 2. 添加全局异常处理器
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )
```

```typescript
// 3. 前端 Store 添加错误处理
async function fetchAgents() {
  loading.value = true
  try {
    const res = await agentApi.list()
    agents.value = res.data.items
  } catch (err) {
    ElMessage.error('Failed to fetch agents')
    console.error('fetchAgents error:', err)
  } finally {
    loading.value = false
  }
}
```

### 短期计划

4. 使用环境变量或密钥管理服务存储 API Key，数据库中只存储加密后的值
5. 为所有 CRUD 操作添加结构化日志
6. 为工作流执行添加开始/结束/节点级别的日志
7. 创建自定义异常层级（NotFoundError, ConfigError, ExecutionError）

### 长期改进

8. 集成 Sentry 等错误监控服务
9. 添加请求级别的 trace ID，便于跨层追踪错误
10. 实现前端统一错误边界和远程日志上报
