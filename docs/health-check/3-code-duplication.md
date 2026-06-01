# 3. 代码重复分析报告

## 3.1 后端 Service 层 CRUD 模式重复

### 问题描述

`agent_service.py`、`workflow_service.py`、`llm_service.py` 三个 Service 文件包含几乎完全相同的 CRUD 方法结构，仅 Model 类和 Schema 类不同。

### 重复项 1：list 方法

三个 Service 的 list 方法结构完全一致：

- `backend/app/services/agent_service.py:13-14`
- `backend/app/services/workflow_service.py:13-14`
- `backend/app/services/llm_service.py:12-13`

```python
# agent_service.py
def list_agents(self, skip: int = 0, limit: int = 100) -> List[Agent]:
    return self.db.query(Agent).offset(skip).limit(limit).all()

# workflow_service.py
def list_workflows(self, skip: int = 0, limit: int = 100) -> List[Workflow]:
    return self.db.query(Workflow).offset(skip).limit(limit).all()

# llm_service.py
def list_configs(self, skip: int = 0, limit: int = 100) -> List[LLMConfig]:
    return self.db.query(LLMConfig).offset(skip).limit(limit).all()
```

### 重复项 2：get 方法

三个 Service 的 get 方法结构完全一致：

- `backend/app/services/agent_service.py:16-17`
- `backend/app/services/workflow_service.py:16-17`
- `backend/app/services/llm_service.py:15-16`

```python
def get_agent(self, agent_id: int) -> Optional[Agent]:
    return self.db.query(Agent).filter(Agent.id == agent_id).first()
```

### 重复项 3：create 方法的 try/except/rollback 模式

三个 Service 的 create 方法都包含相同的数据库事务处理模式：

- `backend/app/services/agent_service.py:29-35`
- `backend/app/services/workflow_service.py:29-35`
- `backend/app/services/llm_service.py:25-31`

```python
try:
    self.db.add(db_obj)
    self.db.commit()
    self.db.refresh(db_obj)
except Exception:
    self.db.rollback()
    raise
```

### 重复项 4：update 方法

三个 Service 的 update 方法结构几乎完全一致：

- `backend/app/services/agent_service.py:38-58`
- `backend/app/services/workflow_service.py:38-58`
- `backend/app/services/llm_service.py:34-49`

核心模式：
```python
def update_*(self, id: int, schema: UpdateSchema) -> Optional[Model]:
    db_obj = self.get_*(id)
    if db_obj is None:
        return None
    update_data = schema.model_dump(exclude_unset=True)
    # 对于包含嵌套 config 的 service，还有额外的 model_dump 处理
    for key, value in update_data.items():
        setattr(db_obj, key, value)
    try:
        self.db.commit()
        self.db.refresh(db_obj)
    except Exception:
        self.db.rollback()
        raise
    return db_obj
```

### 重复项 5：delete 方法

三个 Service 的 delete 方法结构完全一致：

- `backend/app/services/agent_service.py:60-70`
- `backend/app/services/workflow_service.py:60-70`
- `backend/app/services/llm_service.py:51-61`

```python
def delete_*(self, id: int) -> bool:
    db_obj = self.get_*(id)
    if db_obj is None:
        return False
    try:
        self.db.delete(db_obj)
        self.db.commit()
    except Exception:
        self.db.rollback()
        raise
    return True
```

### 重构建议

引入泛型 BaseCrudService 基类：

```python
from typing import Generic, TypeVar, Type, Optional, List
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.models.database import Base

ModelType = TypeVar("ModelType", bound=Base)
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)


class BaseCrudService(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    def __init__(self, db: Session, model: Type[ModelType]):
        self.db = db
        self.model = model

    def list(self, skip: int = 0, limit: int = 100) -> List[ModelType]:
        return self.db.query(self.model).offset(skip).limit(limit).all()

    def get(self, obj_id: int) -> Optional[ModelType]:
        return self.db.query(self.model).filter(self.model.id == obj_id).first()

    def create(self, schema: CreateSchemaType) -> ModelType:
        db_obj = self._build_create_obj(schema)
        self._commit(db_obj)
        return db_obj

    def update(self, obj_id: int, schema: UpdateSchemaType) -> Optional[ModelType]:
        db_obj = self.get(obj_id)
        if db_obj is None:
            return None
        update_data = schema.model_dump(exclude_unset=True)
        self._apply_update(db_obj, update_data)
        self._commit(db_obj)
        return db_obj

    def delete(self, obj_id: int) -> bool:
        db_obj = self.get(obj_id)
        if db_obj is None:
            return False
        try:
            self.db.delete(db_obj)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
        return True

    def _build_create_obj(self, schema: CreateSchemaType) -> ModelType:
        """子类重写以自定义创建逻辑"""
        raise NotImplementedError

    def _apply_update(self, db_obj: ModelType, update_data: dict):
        """子类可重写以自定义更新逻辑（如嵌套 config 处理）"""
        for key, value in update_data.items():
            setattr(db_obj, key, value)

    def _commit(self, db_obj: ModelType):
        try:
            self.db.add(db_obj)
            self.db.commit()
            self.db.refresh(db_obj)
        except Exception:
            self.db.rollback()
            raise
```

子类只需实现 `_build_create_obj` 和可选的 `_apply_update`：

```python
class AgentService(BaseCrudService[Agent, AgentCreate, AgentUpdate]):
    def __init__(self, db: Session):
        super().__init__(db, Agent)

    def _build_create_obj(self, schema: AgentCreate) -> Agent:
        config_dict = schema.config.model_dump() if schema.config else None
        return Agent(name=schema.name, type=schema.type, config=config_dict)

    def _apply_update(self, db_obj: Agent, update_data: dict):
        if "config" in update_data and update_data["config"] is not None:
            if hasattr(update_data["config"], "model_dump"):
                update_data["config"] = update_data["config"].model_dump()
        super()._apply_update(db_obj, update_data)
```

---

## 3.2 后端 API 路由层 CRUD 模式重复

### 问题描述

`api/workflows.py` 和 `api/agents.py` 的路由结构几乎完全一致，包括 list、create、get、update、delete 五个端点。

### 重复项 6：list 路由的 total 计算方式

三个 API 文件使用相同的低效 total 计算方式：

- `backend/app/api/workflows.py:16-21`
- `backend/app/api/agents.py:11-19`
- `backend/app/api/llm.py:17-27`

```python
# 先查全部获取 total，再分页查一次 —— 两次查询
total = len(service.list_*(skip=0, limit=10000))
items = service.list_*(skip=skip, limit=limit)
```

应该使用 `db.query(Model).count()` 一次查询完成。

### 重复项 7：CRUD 路由结构

`workflows.py`（第 15-61 行）和 `agents.py`（第 10-56 行）的路由几乎逐行对应：

```python
@router.get("/", response_model=ListSchema)
def list_*(skip, limit, db): ...

@router.post("/", response_model=ResponseSchema)
def create_*(schema, db): ...

@router.get("/{id}", response_model=ResponseSchema)
def get_*(id, db): ...

@router.put("/{id}", response_model=ResponseSchema)
def update_*(id, schema, db): ...

@router.delete("/{id}")
def delete_*(id, db): ...
```

### 重构建议

对于 total 计算，使用数据库 count：

```python
@router.get("/", response_model=AgentList)
def list_agents(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    service = AgentService(db)
    total = db.query(Agent).count()  # 单次查询
    agents = service.list_agents(skip=skip, limit=limit)
    return AgentList(total=total, items=agents)
```

---

## 3.3 前端 API 模块重复

### 问题描述

`api/agent.ts`、`api/workflow.ts`、`api/llm.ts`、`api/history.ts` 四个文件都独立创建 axios 实例，且导出几乎相同的 CRUD 方法结构。

### 重复项 8：axios 实例创建

四个文件各自创建独立的 axios 实例：

- `frontend/src/api/agent.ts:3`
- `frontend/src/api/workflow.ts:3`
- `frontend/src/api/llm.ts:3`
- `frontend/src/api/history.ts:3`

```typescript
const http = axios.create({ baseURL: '/api/xxx' })
```

### 重复项 9：CRUD 方法签名

`agent.ts`（第 5-21 行）、`workflow.ts`（第 5-24 行）、`llm.ts`（第 6-24 行）的 list/get/create/update/delete 方法结构完全相同。

### 重构建议

创建通用 API 工厂函数：

```typescript
// frontend/src/api/base.ts
import axios from 'axios'

function createApi(baseURL: string) {
  const http = axios.create({ baseURL })
  return {
    list: (params?: Record<string, unknown>) => http.get('/', { params }),
    get: (id: string | number) => http.get(`/${id}`),
    create: (data: Record<string, unknown>) => http.post('/', data),
    update: (id: string | number, data: Record<string, unknown>) => http.put(`/${id}`, data),
    delete: (id: string | number) => http.delete(`/${id}`),
  }
}

export default createApi
```

各模块只需：

```typescript
import createApi from './base'

export default {
  ...createApi('/api/agents'),
  // 如有额外方法可在此扩展
}
```

---

## 3.4 前端 Store 模式重复

### 问题描述

`stores/agent.ts`、`stores/workflow.ts`、`stores/llm.ts` 三个 Store 包含高度相似的状态管理和 CRUD 操作模式。

### 重复项 10：loading 状态管理模式

三个 Store 的每个异步操作都使用相同的 loading 包装模式：

- `frontend/src/stores/agent.ts:10-16, 19-27, 30-39, 42-49`
- `frontend/src/stores/workflow.ts:10-17, 20-27, 30-38, 41-52, 54-63`
- `frontend/src/stores/llm.ts:9-15, 18-26, 29-38, 41-48`

```typescript
async function fetchXxx() {
  loading.value = true
  try {
    const res = await api.list()
    items.value = res.data.items
  } finally {
    loading.value = false
  }
}
```

### 重复项 11：update 操作的索引查找模式

三个 Store 的 update 操作都使用相同的索引查找和替换模式：

- `frontend/src/stores/agent.ts:33-34`
- `frontend/src/stores/workflow.ts:44-45`
- `frontend/src/stores/llm.ts:33-34`

```typescript
const idx = items.value.findIndex((x: any) => x.id === id)
if (idx !== -1) items.value[idx] = res.data
```

### 重复项 12：delete 操作的 filter 模式

三个 Store 的 delete 操作都使用相同的 filter 模式：

- `frontend/src/stores/agent.ts:45`
- `frontend/src/stores/workflow.ts:58`
- `frontend/src/stores/llm.ts:45`

```typescript
items.value = items.value.filter((x: any) => x.id !== id)
```

### 重构建议

创建通用 composable：

```typescript
// frontend/src/composables/useCrudStore.ts
import { ref } from 'vue'

export function useCrudStore<T extends { id: string | number }>(api: {
  list: (params?: any) => Promise<any>
  create: (data: any) => Promise<any>
  update: (id: string, data: any) => Promise<any>
  delete: (id: string) => Promise<any>
}) {
  const items = ref<T[]>([]) as any
  const loading = ref(false)

  async function fetchAll() {
    loading.value = true
    try {
      const res = await api.list()
      items.value = res.data.items
    } finally {
      loading.value = false
    }
  }

  async function create(data: Record<string, unknown>) {
    loading.value = true
    try {
      const res = await api.create(data)
      items.value.push(res.data)
      return res.data
    } finally {
      loading.value = false
    }
  }

  async function update(id: string, data: Record<string, unknown>) {
    loading.value = true
    try {
      const res = await api.update(id, data)
      const idx = items.value.findIndex((x: any) => x.id === id)
      if (idx !== -1) items.value[idx] = res.data
      return res.data
    } finally {
      loading.value = false
    }
  }

  async function remove(id: string) {
    loading.value = true
    try {
      await api.delete(id)
      items.value = items.value.filter((x: any) => x.id !== id)
    } finally {
      loading.value = false
    }
  }

  return { items, loading, fetchAll, create, update, remove }
}
```

---

## 3.5 前端 View 组件重复

### 问题描述

`AgentView.vue` 和 `LLMView.vue` 包含高度相似的模板和脚本结构。

### 重复项 13：表格 + 对话框 + CRUD 交互模式

两个组件都包含：

- 顶部标题栏 + "Create" 按钮（`AgentView.vue:3-6` / `LLMView.vue:3-6`）
- el-table 显示列表（`AgentView.vue:8-18` / `LLMView.vue:8-18`）
- el-dialog 用于创建/编辑（`AgentView.vue:21-43` / `LLMView.vue:21-46`）
- `openCreateDialog`、`openEditDialog`、`submitForm`、`deleteXxx` 四个函数结构一致
- `isEditing` + `editingId` + `form` + `dialogVisible` 状态管理一致

### 重复项 14：axios 直接调用

`AgentView.vue`（第 68-75 行、第 91-105 行、第 107-116 行）和 `LLMView.vue`（第 73-79 行、第 96-110 行、第 112-121 行）直接使用 axios 而非已有的 API 模块和 Store，导致：
1. 与 Store 层逻辑重复
2. 错误处理不一致
3. 数据不经过 Store 管理，状态不同步

### 重构建议

使用 Store 统一管理数据，并抽取通用的 CRUD 对话框组件：

```vue
<!-- components/CrudDialog.vue -->
<script setup lang="ts">
// 通用 CRUD 对话框逻辑
const props = defineProps<{
  title: string
  modelValue: boolean
  isEditing: boolean
  form: Record<string, unknown>
}>()

const emit = defineEmits<{
  (e: 'update:modelValue', value: boolean): void
  (e: 'submit'): void
}>()
</script>
```

---

## 3.6 Schema 与 Core 模型重复

### 问题描述

`schemas/workflow.py` 和 `core/workflow_engine.py` 定义了相似的 Pydantic 模型。

### 重复项 15：WorkflowDefinition 相关模型

- `backend/app/schemas/workflow.py:6-22` 定义了 `NodeBase`、`EdgeBase`、`WorkflowDefinition`
- `backend/app/core/workflow_engine.py:26-48` 定义了 `NodeDefinition`、`EdgeDefinition`、`WorkflowDefinition`

两组模型字段几乎相同，仅命名和枚举类型使用略有差异。

### 重构建议

统一模型定义，让 core 层复用 schemas 层的模型，或抽取共享的 models 模块：

```python
# app/models/workflow_types.py
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Dict, Any, List

class NodeDefinition(BaseModel):
    id: str
    type: str
    position: Dict[str, float]
    data: Dict[str, Any]

class EdgeDefinition(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    id: str
    source: str
    target: str
    source_handle: Optional[str] = Field(None, alias="sourceHandle")
    target_handle: Optional[str] = Field(None, alias="targetHandle")

class WorkflowGraphDefinition(BaseModel):
    nodes: List[NodeDefinition]
    edges: List[EdgeDefinition]
```

---

## 3.7 重复汇总表

| 编号 | 类型 | 位置 | 严重程度 |
|------|------|------|----------|
| 1-5 | Service 层 CRUD 方法 | agent_service.py, workflow_service.py, llm_service.py | 高 |
| 6 | API 层低效 total 计算 | api/workflows.py:19, agents.py:18, llm.py:25 | 中 |
| 7 | API 层 CRUD 路由结构 | api/workflows.py, agents.py | 中 |
| 8-9 | 前端 API 模块 | api/agent.ts, workflow.ts, llm.ts, history.ts | 中 |
| 10-12 | 前端 Store 模式 | stores/agent.ts, workflow.ts, llm.ts | 中 |
| 13-14 | 前端 View 组件 | AgentView.vue, LLMView.vue | 中 |
| 15 | Schema/Core 模型 | schemas/workflow.py, core/workflow_engine.py | 低 |

**总评：** 项目存在大量模板化重复代码，主要集中在 CRUD 操作层面。通过引入泛型基类和工厂模式，可将约 60% 的重复代码消除，显著降低维护成本。
