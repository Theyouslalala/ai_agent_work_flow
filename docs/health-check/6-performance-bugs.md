# 步骤 6：性能反模式分析报告

## 概述

本报告对 AI Agent 工作流平台进行了全面的性能反模式扫描，识别了可能导致性能瓶颈、内存泄漏和资源浪费的代码模式。

---

## 6.1 N+1 查询模式

### 问题 1：列表接口的重复查询

**位置：** `backend/app/api/workflows.py:19` 和 `backend/app/api/agents.py:18`

**问题描述：**
在 `list_workflows` 和 `list_agents` 函数中，为了获取总数，执行了两次查询：一次获取全部数据计算总数，一次获取分页数据。

```python
# 当前代码（有问题）
@router.get("/", response_model=WorkflowList)
def list_workflows(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = WorkflowService(db)
    total = len(service.list_workflows(skip=0, limit=10000))  # 问题：加载全部数据到内存
    workflows = service.list_workflows(skip=skip, limit=limit)
    return WorkflowList(total=total, items=workflows)
```

**风险：**
- 当数据量大时，`limit=10000` 会将大量数据加载到内存
- 两次数据库查询增加延迟
- 内存消耗与数据量成正比

**优化方案：**

```python
# 优化后的代码
@router.get("/", response_model=WorkflowList)
def list_workflows(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = WorkflowService(db)

    # 使用 count() 查询获取总数，避免加载全部数据
    total = db.query(Workflow).count()

    # 获取分页数据
    workflows = service.list_workflows(skip=skip, limit=limit)

    return WorkflowList(total=total, items=workflows)
```

**涉及文件：**
- `backend/app/api/workflows.py`
- `backend/app/api/agents.py`
- `backend/app/api/llm.py`

---

## 6.2 缺少数据库索引

### 问题 2：常用查询字段缺少索引

**位置：** 所有 ORM 模型文件

**问题描述：**
多个模型的常用查询字段（如外键、状态字段、名称字段）缺少索引，会导致全表扫描。

**受影响的模型和字段：**

#### ExecutionHistory 模型
```python
# backend/app/models/history.py
class ExecutionHistory(Base):
    __tablename__ = "execution_history"

    id = Column(Integer, primary_key=True, index=True)
    workflow_id = Column(Integer, ForeignKey("workflows.id"), nullable=True)  # 缺少索引
    status = Column(String(20), nullable=False)  # 缺少索引
    # ...
```

#### Agent 模型
```python
# backend/app/models/agent.py
class Agent(Base):
    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)  # 缺少索引
    type = Column(String(50), nullable=False)  # 缺少索引
    # ...
```

#### Workflow 模型
```python
# backend/app/models/workflow.py
class Workflow(Base):
    __tablename__ = "workflows"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)  # 缺少索引
    # ...
```

#### LLMConfig 模型
```python
# backend/app/models/llm.py
class LLMConfig(Base):
    __tablename__ = "llm_configs"

    id = Column(Integer, primary_key=True, index=True)
    provider = Column(String(50), nullable=False)  # 缺少索引
    model = Column(String(100), nullable=False)  # 缺少索引
    # ...
```

#### PromptTemplate 模型
```python
# backend/app/models/prompt.py
class PromptTemplate(Base):
    __tablename__ = "prompt_templates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)  # 缺少索引
    category = Column(String(50), nullable=True)  # 缺少索引
    # ...
```

**优化方案：**

```python
# backend/app/models/history.py - 优化后
from sqlalchemy import Index

class ExecutionHistory(Base):
    __tablename__ = "execution_history"

    id = Column(Integer, primary_key=True, index=True)
    workflow_id = Column(Integer, ForeignKey("workflows.id"), nullable=True, index=True)
    status = Column(String(20), nullable=False, index=True)
    started_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    # ...

    # 复合索引
    __table_args__ = (
        Index('idx_workflow_status', 'workflow_id', 'status'),
    )
```

```python
# backend/app/models/agent.py - 优化后
class Agent(Base):
    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    type = Column(String(50), nullable=False, index=True)
    # ...
```

```python
# backend/app/models/workflow.py - 优化后
class Workflow(Base):
    __tablename__ = "workflows"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    # ...
```

```python
# backend/app/models/llm.py - 优化后
class LLMConfig(Base):
    __tablename__ = "llm_configs"

    id = Column(Integer, primary_key=True, index=True)
    provider = Column(String(50), nullable=False, index=True)
    model = Column(String(100), nullable=False, index=True)
    # ...

    __table_args__ = (
        Index('idx_provider_model', 'provider', 'model', unique=True),
    )
```

```python
# backend/app/models/prompt.py - 优化后
class PromptTemplate(Base):
    __tablename__ = "prompt_templates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    category = Column(String(50), nullable=True, index=True)
    # ...
```

---

## 6.3 大对象序列化风险

### 问题 3：JSON 字段无大小限制

**位置：** 多个模型的 JSON 字段

**问题描述：**
多个模型使用 JSON 字段存储配置和定义，但没有大小限制，可能导致：
- 数据库膨胀
- 内存溢出
- 序列化/反序列化性能下降

**受影响的字段：**

```python
# Agent 模型
config = Column(JSON, nullable=True)  # 无大小限制

# Workflow 模型
definition = Column(JSON, nullable=True)  # 无大小限制，可能包含大量节点

# LLMConfig 模型
config = Column(JSON, nullable=True)  # 无大小限制

# PromptTemplate 模型
variables = Column(JSON, nullable=True)  # 无大小限制
template = Column(Text, nullable=False)  # Text 字段无长度限制

# ExecutionHistory 模型
input_data = Column(JSON, nullable=True)  # 无大小限制
output_data = Column(JSON, nullable=True)  # 无大小限制
```

**优化方案：**

1. **在 Schema 层添加验证：**

```python
# backend/app/schemas/workflow.py - 优化后
class WorkflowDefinition(BaseModel):
    nodes: List[NodeBase] = Field(..., max_length=100)  # 限制节点数量
    edges: List[EdgeBase] = Field(..., max_length=500)  # 限制边数量

    @validator('nodes')
    def validate_nodes_size(cls, v):
        """验证节点数据大小"""
        import json
        total_size = sum(len(json.dumps(node.dict())) for node in v)
        if total_size > 1_000_000:  # 1MB 限制
            raise ValueError('节点数据过大')
        return v
```

```python
# backend/app/schemas/agent.py - 优化后
class AgentConfig(BaseModel):
    model: Optional[str] = None
    system_prompt: Optional[str] = Field(None, max_length=10000)  # 限制提示词长度
    tools: Optional[List[str]] = Field(None, max_length=50)
    max_iterations: int = Field(10, gt=0, le=100)
    temperature: float = Field(0.7, ge=0.0, le=2.0)
```

2. **在数据库层面添加约束：**

```python
# 使用 String 替代 JSON 并设置长度限制（适用于 SQLite）
# 或在应用层面进行验证
```

---

## 6.4 内存泄漏风险

### 问题 4：全局对象无限增长

**位置：**
- `backend/app/core/workflow_engine.py:265`
- `backend/app/core/agent_engine.py:206`

**问题描述：**
全局单例对象中的字典会无限增长，永不清理。

```python
# backend/app/core/workflow_engine.py
class WorkflowEngine:
    def __init__(self):
        self.definitions: Dict[int, WorkflowDefinition] = {}  # 无限增长

# 全局实例
workflow_engine = WorkflowEngine()
```

```python
# backend/app/core/agent_engine.py
class AgentEngine:
    def __init__(self):
        self.agents: Dict[str, Agent] = {}  # 无限增长

# 全局实例
agent_engine = AgentEngine()
```

**风险：**
- 长时间运行后内存持续增长
- 工作流和 Agent 定义永远不会被清理
- 可能导致 OOM（Out of Memory）

**优化方案：**

```python
# backend/app/core/workflow_engine.py - 优化后
from collections import OrderedDict
from typing import Optional
import time

class LRUCache:
    """简单的 LRU 缓存实现"""

    def __init__(self, max_size: int = 100, ttl: int = 3600):
        self.cache: OrderedDict = OrderedDict()
        self.max_size = max_size
        self.ttl = ttl  # 生存时间（秒）
        self.timestamps: Dict[int, float] = {}

    def get(self, key: int) -> Optional[WorkflowDefinition]:
        if key in self.cache:
            # 检查是否过期
            if time.time() - self.timestamps[key] > self.ttl:
                self._remove(key)
                return None
            # 移到末尾（最近使用）
            self.cache.move_to_end(key)
            return self.cache[key]
        return None

    def put(self, key: int, value: WorkflowDefinition):
        if key in self.cache:
            self.cache.move_to_end(key)
        else:
            if len(self.cache) >= self.max_size:
                # 移除最久未使用的
                oldest_key = next(iter(self.cache))
                self._remove(oldest_key)
            self.cache[key] = value
        self.timestamps[key] = time.time()

    def _remove(self, key: int):
        if key in self.cache:
            del self.cache[key]
            del self.timestamps[key]

    def clear(self):
        self.cache.clear()
        self.timestamps.clear()


class WorkflowEngine:
    def __init__(self, max_cache_size: int = 100):
        self.definitions = LRUCache(max_size=max_cache_size)

    def load_workflow(self, workflow_id: int, definition: Dict[str, Any]):
        """加载工作流定义"""
        self.definitions.put(workflow_id, WorkflowDefinition(**definition))

    def get_workflow(self, workflow_id: int) -> Optional[WorkflowDefinition]:
        """获取工作流定义"""
        return self.definitions.get(workflow_id)
```

```python
# backend/app/core/agent_engine.py - 优化后
import time
from threading import Lock

class AgentEngine:
    def __init__(self, max_agents: int = 1000):
        self.agents: Dict[str, Agent] = {}
        self.agent_timestamps: Dict[str, float] = {}
        self.max_agents = max_agents
        self._lock = Lock()

    def create_agent(self, config: AgentConfig) -> Agent:
        """创建 Agent，带自动清理"""
        with self._lock:
            # 检查是否需要清理
            if len(self.agents) >= self.max_agents:
                self._cleanup_old_agents()

            agent_class = _AGENT_REGISTRY.get(config.type)
            if agent_class is None:
                raise ValueError(f"Unknown agent type: {config.type}")

            # ... 创建 Agent 的逻辑 ...

            self.agents[config.name] = agent
            self.agent_timestamps[config.name] = time.time()
            return agent

    def _cleanup_old_agents(self, max_age: int = 3600):
        """清理超过 max_age 秒的 Agent"""
        current_time = time.time()
        expired_agents = [
            name for name, timestamp in self.agent_timestamps.items()
            if current_time - timestamp > max_age
        ]
        for name in expired_agents:
            self._remove_agent(name)

        # 如果还是太多，移除最旧的
        if len(self.agents) >= self.max_agents:
            sorted_agents = sorted(
                self.agent_timestamps.items(),
                key=lambda x: x[1]
            )
            for name, _ in sorted_agents[:len(sorted_agents) // 2]:
                self._remove_agent(name)

    def _remove_agent(self, name: str):
        """移除 Agent"""
        if name in self.agents:
            del self.agents[name]
        if name in self.agent_timestamps:
            del self.agent_timestamps[name]
```

---

## 6.5 同步阻塞 I/O 在异步上下文中

### 问题 5：数据库操作在异步函数中同步执行

**位置：** 多个 service 文件

**问题描述：**
在 `async` 函数中使用同步的数据库操作，会阻塞事件循环。

```python
# backend/app/services/workflow_service.py
async def execute_workflow(self, workflow_id: int, input_data: Any) -> Any:
    # 同步数据库查询在异步函数中
    db_workflow = self.get_workflow(workflow_id)  # 阻塞操作
    if db_workflow is None:
        raise ValueError(f"Workflow {workflow_id} not found")

    workflow_engine.load_workflow(workflow_id, db_workflow.definition)
    result = await workflow_engine.execute_workflow(workflow_id, input_data)
    return result
```

**风险：**
- 同步数据库操作会阻塞整个事件循环
- 在高并发场景下严重影响性能
- 可能导致请求超时

**优化方案：**

```python
# backend/app/services/workflow_service.py - 优化后
import asyncio
from sqlalchemy.orm import Session
from concurrent.futures import ThreadPoolExecutor

# 创建线程池
executor = ThreadPoolExecutor(max_workers=10)

class WorkflowService:
    def __init__(self, db: Session):
        self.db = db

    def _get_workflow_sync(self, workflow_id: int):
        """同步获取工作流（在线程池中运行）"""
        return self.db.query(Workflow).filter(Workflow.id == workflow_id).first()

    async def execute_workflow(self, workflow_id: int, input_data: Any) -> Any:
        """异步执行工作流"""
        # 在线程池中执行同步数据库操作
        loop = asyncio.get_event_loop()
        db_workflow = await loop.run_in_executor(
            executor,
            self._get_workflow_sync,
            workflow_id
        )

        if db_workflow is None:
            raise ValueError(f"Workflow {workflow_id} not found")

        workflow_engine.load_workflow(workflow_id, db_workflow.definition)
        result = await workflow_engine.execute_workflow(workflow_id, input_data)
        return result
```

**更好的方案：使用 async SQLAlchemy**

```python
# backend/app/models/database.py - 使用 async SQLAlchemy
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

engine = create_async_engine(
    settings.DATABASE_URL.replace("sqlite://", "sqlite+aiosqlite://"),
    echo=settings.DEBUG,
)

AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
```

---

## 6.6 其他性能问题

### 问题 6：缺少分页优化

**位置：** `backend/app/api/workflows.py:19`

**问题描述：**
使用 `offset` 进行分页在大数据量时性能差。

```python
# 当前代码
def list_workflows(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = WorkflowService(db)
    workflows = service.list_workflows(skip=skip, limit=limit)
```

**优化方案：使用游标分页**

```python
# 优化后 - 使用游标分页
from typing import Optional
from datetime import datetime

@router.get("/", response_model=WorkflowList)
def list_workflows(
    cursor: Optional[int] = None,
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    """获取工作流列表（游标分页）"""
    query = db.query(Workflow)

    if cursor:
        query = query.filter(Workflow.id > cursor)

    workflows = query.order_by(Workflow.id).limit(limit).all()

    return WorkflowList(
        total=db.query(Workflow).count(),
        items=workflows,
        next_cursor=workflows[-1].id if workflows else None,
    )
```

### 问题 7：缺少查询结果缓存

**位置：** 所有 GET 请求

**问题描述：**
频繁查询相同数据没有缓存，增加数据库负载。

**优化方案：添加 Redis 缓存**

```python
# backend/app/utils/cache.py - 新增缓存工具
import redis
import json
from typing import Optional, Any
from functools import wraps

redis_client = redis.Redis(host='localhost', port=6379, db=0)

def cache_result(ttl: int = 300):
    """缓存装饰器"""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # 生成缓存键
            cache_key = f"{func.__name__}:{hash(str(args) + str(kwargs))}"

            # 尝试从缓存获取
            cached = redis_client.get(cache_key)
            if cached:
                return json.loads(cached)

            # 执行函数
            result = await func(*args, **kwargs)

            # 存入缓存
            redis_client.setex(cache_key, ttl, json.dumps(result))

            return result
        return wrapper
    return decorator
```

---

## 6.7 性能优化优先级

| 优先级 | 问题 | 影响 | 建议修复时间 |
|--------|------|------|--------------|
| 🔴 高 | N+1 查询（问题 1） | 高并发时严重影响性能 | 立即 |
| 🔴 高 | 内存泄漏（问题 4） | 长期运行导致 OOM | 立即 |
| 🟡 中 | 缺少索引（问题 2） | 查询性能下降 | 1 周内 |
| 🟡 中 | 同步阻塞 I/O（问题 5） | 高并发时性能差 | 1 周内 |
| 🟢 低 | JSON 大小限制（问题 3） | 极端情况下内存溢出 | 2 周内 |
| 🟢 低 | 分页优化（问题 6） | 大数据量时性能差 | 2 周内 |
| 🟢 低 | 缓存缺失（问题 7） | 数据库负载高 | 2 周内 |

---

## 总结

本次扫描共发现 **7 类性能反模式**，其中：

- **高优先级问题 2 个**：N+1 查询和内存泄漏，需要立即修复
- **中优先级问题 3 个**：索引缺失、同步阻塞 I/O，建议 1 周内修复
- **低优先级问题 2 个**：JSON 限制、分页优化，建议 2 周内修复

所有优化方案已提供，可直接应用到代码库中。
