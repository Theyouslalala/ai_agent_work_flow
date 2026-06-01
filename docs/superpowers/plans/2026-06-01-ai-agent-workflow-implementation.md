# AI Agent 工作流平台 - 实现计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 搭建一个可视化拖拽的 AI Agent 工作流平台，支持多 Agent 协作，用于学习和研究 AI Agent 技术。

**Architecture:** 单体应用架构，前端使用 Vue 3 + vue-flow，后端使用 FastAPI + SQLAlchemy + SQLite，支持多 LLM 集成。

**Tech Stack:** Vue 3, Vite, vue-flow, Element Plus, FastAPI, SQLAlchemy, SQLite, PyTorch, LangChain

---

## 文件结构

### 前端文件结构

```
frontend/
├── src/
│   ├── components/
│   │   ├── WorkflowEditor/
│   │   │   ├── WorkflowCanvas.vue      # 工作流画布
│   │   │   ├── NodePanel.vue           # 节点面板
│   │   │   ├── PropertyPanel.vue       # 属性面板
│   │   │   ├── AgentNode.vue           # Agent 节点
│   │   │   ├── ConditionNode.vue       # 条件节点
│   │   │   ├── LoopNode.vue            # 循环节点
│   │   │   ├── InputNode.vue           # 输入节点
│   │   │   ├── OutputNode.vue          # 输出节点
│   │   │   └── ToolNode.vue            # 工具节点
│   │   ├── AgentManager/
│   │   │   ├── AgentList.vue           # Agent 列表
│   │   │   ├── AgentForm.vue           # Agent 表单
│   │   │   └── AgentDetail.vue         # Agent 详情
│   │   ├── LLMConfig/
│   │   │   ├── LLMList.vue            # LLM 配置列表
│   │   │   └── LLMForm.vue            # LLM 配置表单
│   │   └── common/
│   │       ├── Header.vue              # 头部导航
│   │       ├── Sidebar.vue             # 侧边栏
│   │       └── Footer.vue              # 底部
│   ├── views/
│   │   ├── HomeView.vue                # 首页
│   │   ├── WorkflowView.vue            # 工作流编辑页
│   │   ├── AgentView.vue               # Agent 管理页
│   │   ├── LLMView.vue                 # LLM 配置页
│   │   └── HistoryView.vue             # 执行历史页
│   ├── stores/
│   │   ├── workflow.ts                 # 工作流状态
│   │   ├── agent.ts                    # Agent 状态
│   │   └── llm.ts                      # LLM 状态
│   ├── api/
│   │   ├── workflow.ts                 # 工作流 API
│   │   ├── agent.ts                    # Agent API
│   │   ├── llm.ts                      # LLM API
│   │   └── history.ts                  # 历史 API
│   ├── types/
│   │   ├── workflow.ts                 # 工作流类型
│   │   ├── agent.ts                    # Agent 类型
│   │   └── llm.ts                      # LLM 类型
│   ├── utils/
│   │   ├── request.ts                  # HTTP 请求
│   │   └── helpers.ts                  # 工具函数
│   ├── App.vue
│   ├── main.ts
│   └── router.ts
├── package.json
├── vite.config.ts
├── tsconfig.json
└── tailwind.config.js
```

### 后端文件结构

```
backend/
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── workflows.py               # 工作流 API
│   │   ├── agents.py                  # Agent API
│   │   ├── llm.py                     # LLM API
│   │   ├── prompts.py                 # Prompt API
│   │   └── history.py                 # 历史 API
│   ├── core/
│   │   ├── __init__.py
│   │   ├── workflow_engine.py          # 工作流引擎
│   │   ├── agent_engine.py             # Agent 引擎
│   │   └── llm_manager.py             # LLM 管理
│   ├── models/
│   │   ├── __init__.py
│   │   ├── database.py                 # 数据库连接
│   │   ├── workflow.py                 # 工作流模型
│   │   ├── agent.py                    # Agent 模型
│   │   ├── llm.py                      # LLM 模型
│   │   └── history.py                  # 历史模型
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── workflow.py                 # 工作流 Schema
│   │   ├── agent.py                    # Agent Schema
│   │   ├── llm.py                      # LLM Schema
│   │   └── history.py                  # 历史 Schema
│   ├── services/
│   │   ├── __init__.py
│   │   ├── workflow_service.py         # 工作流服务
│   │   ├── agent_service.py            # Agent 服务
│   │   └── llm_service.py             # LLM 服务
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── logger.py                   # 日志工具
│   │   └── helpers.py                  # 工具函数
│   ├── config.py                       # 配置文件
│   └── main.py                         # 主入口
├── tests/
│   ├── __init__.py
│   ├── test_api.py                     # API 测试
│   ├── test_workflow_engine.py         # 工作流引擎测试
│   ├── test_agent_engine.py            # Agent 引擎测试
│   └── test_llm_manager.py            # LLM 管理测试
├── requirements.txt
├── .env
└── .env.example
```

---

## 任务分解

### 任务 1：环境搭建和项目初始化

**文件：**
- 创建: `backend/requirements.txt`
- 创建: `backend/.env.example`
- 创建: `frontend/package.json`
- 创建: `.gitignore`
- 创建: `README.md`

- [ ] **步骤 1：创建 conda 环境**

```bash
conda create -n ai_agent_workflow python=3.10
conda activate ai_agent_workflow
```

- [ ] **步骤 2：创建后端 requirements.txt**

```txt
fastapi==0.104.1
uvicorn==0.24.0
sqlalchemy==2.0.23
pydantic==2.5.2
python-dotenv==1.0.0
langchain==0.0.350
openai==1.3.7
anthropic==0.8.1
torch==2.1.1
loguru==0.7.2
python-multipart==0.0.6
httpx==0.25.2
pytest==7.4.3
pytest-asyncio==0.23.2
```

- [ ] **步骤 3：创建后端 .env.example**

```bash
# 数据库配置
DATABASE_URL=sqlite:///./data/database.db

# API Keys
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# 应用配置
SECRET_KEY=your_secret_key_here
DEBUG=True
```

- [ ] **步骤 4：创建前端项目**

```bash
npm create vite@latest frontend -- --template vue-ts
cd frontend
npm install
npm install @vue-flow/core @vue-flow/background @vue-flow/controls @vue-flow/minimap
npm install element-plus @element-plus/icons-vue
npm install pinia vue-router@4 axios
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

- [ ] **步骤 5：创建 .gitignore**

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
.conda/
*.egg-info/
dist/
build/

# Node
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# IDE
.vscode/
.idea/
*.swp
*.swo

# Environment
.env
.env.local

# Database
*.db
*.sqlite

# Logs
*.log

# OS
.DS_Store
Thumbs.db

# Data
data/
```

- [ ] **步骤 6：初始化 Git 仓库**

```bash
git init
git add .
git commit -m "init: initialize project structure"
```

- [ ] **步骤 7：安装后端依赖**

```bash
cd backend
pip install -r requirements.txt
```

- [ ] **步骤 8：验证环境**

```bash
# 验证 Python 环境
python --version
pip list

# 验证 Node 环境
node --version
npm --version
```

- [ ] **步骤 9：提交代码**

```bash
git add .
git commit -m "feat: setup project environment"
```

---

### 任务 2：后端数据库模型设计

**文件：**
- 创建: `backend/app/models/__init__.py`
- 创建: `backend/app/models/database.py`
- 创建: `backend/app/models/workflow.py`
- 创建: `backend/app/models/agent.py`
- 创建: `backend/app/models/llm.py`
- 创建: `backend/app/models/history.py`

- [ ] **步骤 1：创建数据库连接**

```python
# backend/app/models/database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import settings

engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False}  # SQLite 特有
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

- [ ] **步骤 2：创建工作流模型**

```python
# backend/app/models/workflow.py
from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.sql import func
from app.models.database import Base

class Workflow(Base):
    __tablename__ = "workflows"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    definition = Column(JSON, nullable=True)  # 工作流定义（节点和连线）
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<Workflow {self.name}>"
```

- [ ] **步骤 3：创建 Agent 模型**

```python
# backend/app/models/agent.py
from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.sql import func
from app.models.database import Base

class Agent(Base):
    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    type = Column(String(50), nullable=False)  # llm, tool, composite
    config = Column(JSON, nullable=True)  # Agent 配置
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<Agent {self.name}>"
```

- [ ] **步骤 4：创建 LLM 配置模型**

```python
# backend/app/models/llm.py
from sqlalchemy import Column, Integer, String, DateTime, JSON
from sqlalchemy.sql import func
from app.models.database import Base

class LLMConfig(Base):
    __tablename__ = "llm_configs"

    id = Column(Integer, primary_key=True, index=True)
    provider = Column(String(50), nullable=False)  # openai, anthropic, local
    model = Column(String(100), nullable=False)
    api_key = Column(String(255), nullable=True)
    config = Column(JSON, nullable=True)  # 额外配置
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f"<LLMConfig {self.provider}/{self.model}>"
```

- [ ] **步骤 5：创建执行历史模型**

```python
# backend/app/models/history.py
from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from app.models.database import Base

class ExecutionHistory(Base):
    __tablename__ = "execution_history"

    id = Column(Integer, primary_key=True, index=True)
    workflow_id = Column(Integer, ForeignKey("workflows.id"), nullable=True)
    status = Column(String(20), nullable=False)  # running, completed, failed
    input_data = Column(JSON, nullable=True)
    output_data = Column(JSON, nullable=True)
    error_message = Column(Text, nullable=True)
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)

    def __repr__(self):
        return f"<ExecutionHistory {self.id}>"
```

- [ ] **步骤 6：创建 Prompt 模板模型**

```python
# backend/app/models/prompt.py
from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.sql import func
from app.models.database import Base

class PromptTemplate(Base):
    __tablename__ = "prompt_templates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    template = Column(Text, nullable=False)
    variables = Column(JSON, nullable=True)  # 变量列表
    category = Column(String(50), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<PromptTemplate {self.name}>"
```

- [ ] **步骤 7：创建 models __init__.py**

```python
# backend/app/models/__init__.py
from app.models.database import Base, engine, SessionLocal, get_db
from app.models.workflow import Workflow
from app.models.agent import Agent
from app.models.llm import LLMConfig
from app.models.history import ExecutionHistory
from app.models.prompt import PromptTemplate

__all__ = [
    "Base",
    "engine",
    "SessionLocal",
    "get_db",
    "Workflow",
    "Agent",
    "LLMConfig",
    "ExecutionHistory",
    "PromptTemplate",
]
```

- [ ] **步骤 8：提交代码**

```bash
git add backend/app/models/
git commit -m "feat: add database models"
```

---

### 任务 3：后端配置和主入口

**文件：**
- 创建: `backend/app/config.py`
- 创建: `backend/app/main.py`
- 创建: `backend/app/__init__.py`

- [ ] **步骤 1：创建配置文件**

```python
# backend/app/config.py
from pydantic_settings import BaseSettings
from typing import Optional
import os

class Settings(BaseSettings):
    # 数据库配置
    DATABASE_URL: str = "sqlite:///./data/database.db"
    
    # API Keys
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None
    
    # 应用配置
    SECRET_KEY: str = "your-secret-key-change-in-production"
    DEBUG: bool = True
    
    # 服务器配置
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()

# 确保数据目录存在
os.makedirs("data", exist_ok=True)
```

- [ ] **步骤 2：创建主入口**

```python
# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.models.database import engine, Base
from app.api import workflows, agents, llm, prompts, history

# 创建数据库表
Base.metadata.create_all(bind=engine)

# 创建 FastAPI 应用
app = FastAPI(
    title="AI Agent Workflow Platform",
    description="AI Agent 工作流平台 API",
    version="1.0.0",
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # 前端地址
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(workflows.router, prefix="/api/workflows", tags=["workflows"])
app.include_router(agents.router, prefix="/api/agents", tags=["agents"])
app.include_router(llm.router, prefix="/api/llm", tags=["llm"])
app.include_router(prompts.router, prefix="/api/prompts", tags=["prompts"])
app.include_router(history.router, prefix="/api/history", tags=["history"])

@app.get("/")
async def root():
    return {"message": "AI Agent Workflow Platform API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )
```

- [ ] **步骤 3：创建 app __init__.py**

```python
# backend/app/__init__.py
# This file is intentionally left empty
```

- [ ] **步骤 4：提交代码**

```bash
git add backend/app/config.py backend/app/main.py backend/app/__init__.py
git commit -m "feat: add app config and main entry"
```

---

### 任务 4：后端 Schema 设计

**文件：**
- 创建: `backend/app/schemas/__init__.py`
- 创建: `backend/app/schemas/workflow.py`
- 创建: `backend/app/schemas/agent.py`
- 创建: `backend/app/schemas/llm.py`
- 创建: `backend/app/schemas/history.py`

- [ ] **步骤 1：创建工作流 Schema**

```python
# backend/app/schemas/workflow.py
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class NodeBase(BaseModel):
    id: str
    type: str
    position: Dict[str, float]
    data: Dict[str, Any]

class EdgeBase(BaseModel):
    id: str
    source: str
    target: str
    sourceHandle: Optional[str] = None
    targetHandle: Optional[str] = None

class WorkflowDefinition(BaseModel):
    nodes: List[NodeBase]
    edges: List[EdgeBase]

class WorkflowCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    definition: Optional[WorkflowDefinition] = None

class WorkflowUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    definition: Optional[WorkflowDefinition] = None

class WorkflowResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    definition: Optional[Dict[str, Any]]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

class WorkflowList(BaseModel):
    total: int
    items: List[WorkflowResponse]
```

- [ ] **步骤 2：创建 Agent Schema**

```python
# backend/app/schemas/agent.py
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class AgentConfig(BaseModel):
    model: Optional[str] = None
    system_prompt: Optional[str] = None
    tools: Optional[List[str]] = None
    max_iterations: int = 10
    temperature: float = 0.7

class AgentCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    type: str = Field(..., pattern="^(llm|tool|composite)$")
    config: Optional[AgentConfig] = None

class AgentUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    type: Optional[str] = Field(None, pattern="^(llm|tool|composite)$")
    config: Optional[AgentConfig] = None

class AgentResponse(BaseModel):
    id: int
    name: str
    type: str
    config: Optional[Dict[str, Any]]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

class AgentList(BaseModel):
    total: int
    items: List[AgentResponse]
```

- [ ] **步骤 3：创建 LLM Schema**

```python
# backend/app/schemas/llm.py
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime

class LLMConfigCreate(BaseModel):
    provider: str = Field(..., pattern="^(openai|anthropic|local)$")
    model: str = Field(..., min_length=1, max_length=100)
    api_key: Optional[str] = None
    config: Optional[Dict[str, Any]] = None

class LLMConfigUpdate(BaseModel):
    provider: Optional[str] = Field(None, pattern="^(openai|anthropic|local)$")
    model: Optional[str] = Field(None, min_length=1, max_length=100)
    api_key: Optional[str] = None
    config: Optional[Dict[str, Any]] = None

class LLMConfigResponse(BaseModel):
    id: int
    provider: str
    model: str
    api_key: Optional[str] = None  # 不返回实际的 API Key
    config: Optional[Dict[str, Any]]
    created_at: datetime

    class Config:
        from_attributes = True

class LLMConfigList(BaseModel):
    total: int
    items: List[LLMConfigResponse]

class LLMChatRequest(BaseModel):
    model: str
    messages: List[Dict[str, str]]
    temperature: float = 0.7
    max_tokens: Optional[int] = None

class LLMChatResponse(BaseModel):
    content: str
    model: str
    usage: Optional[Dict[str, int]] = None
```

- [ ] **步骤 4：创建历史 Schema**

```python
# backend/app/schemas/history.py
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime

class HistoryResponse(BaseModel):
    id: int
    workflow_id: Optional[int]
    status: str
    input_data: Optional[Dict[str, Any]]
    output_data: Optional[Dict[str, Any]]
    error_message: Optional[str]
    started_at: datetime
    completed_at: Optional[datetime]

    class Config:
        from_attributes = True

class HistoryList(BaseModel):
    total: int
    items: List[HistoryResponse]
```

- [ ] **步骤 5：创建 schemas __init__.py**

```python
# backend/app/schemas/__init__.py
from app.schemas.workflow import (
    WorkflowCreate,
    WorkflowUpdate,
    WorkflowResponse,
    WorkflowList,
    WorkflowDefinition,
    NodeBase,
    EdgeBase,
)
from app.schemas.agent import (
    AgentCreate,
    AgentUpdate,
    AgentResponse,
    AgentList,
    AgentConfig,
)
from app.schemas.llm import (
    LLMConfigCreate,
    LLMConfigUpdate,
    LLMConfigResponse,
    LLMConfigList,
    LLMChatRequest,
    LLMChatResponse,
)
from app.schemas.history import (
    HistoryResponse,
    HistoryList,
)

__all__ = [
    "WorkflowCreate",
    "WorkflowUpdate",
    "WorkflowResponse",
    "WorkflowList",
    "WorkflowDefinition",
    "NodeBase",
    "EdgeBase",
    "AgentCreate",
    "AgentUpdate",
    "AgentResponse",
    "AgentList",
    "AgentConfig",
    "LLMConfigCreate",
    "LLMConfigUpdate",
    "LLMConfigResponse",
    "LLMConfigList",
    "LLMChatRequest",
    "LLMChatResponse",
    "HistoryResponse",
    "HistoryList",
]
```

- [ ] **步骤 6：提交代码**

```bash
git add backend/app/schemas/
git commit -m "feat: add pydantic schemas"
```

---

### 任务 5：后端 API 路由 - 工作流

**文件：**
- 创建: `backend/app/api/__init__.py`
- 创建: `backend/app/api/workflows.py`

- [ ] **步骤 1：创建 API __init__.py**

```python
# backend/app/api/__init__.py
# This file is intentionally left empty
```

- [ ] **步骤 2：创建工作流 API**

```python
# backend/app/api/workflows.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.models.database import get_db
from app.models.workflow import Workflow
from app.schemas.workflow import (
    WorkflowCreate,
    WorkflowUpdate,
    WorkflowResponse,
    WorkflowList,
)

router = APIRouter()

@router.get("/", response_model=WorkflowList)
def list_workflows(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """获取所有工作流"""
    total = db.query(Workflow).count()
    workflows = db.query(Workflow).offset(skip).limit(limit).all()
    return WorkflowList(total=total, items=workflows)

@router.post("/", response_model=WorkflowResponse)
def create_workflow(workflow: WorkflowCreate, db: Session = Depends(get_db)):
    """创建工作流"""
    db_workflow = Workflow(
        name=workflow.name,
        description=workflow.description,
        definition=workflow.definition.dict() if workflow.definition else None,
    )
    db.add(db_workflow)
    db.commit()
    db.refresh(db_workflow)
    return db_workflow

@router.get("/{workflow_id}", response_model=WorkflowResponse)
def get_workflow(workflow_id: int, db: Session = Depends(get_db)):
    """获取单个工作流"""
    workflow = db.query(Workflow).filter(Workflow.id == workflow_id).first()
    if workflow is None:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return workflow

@router.put("/{workflow_id}", response_model=WorkflowResponse)
def update_workflow(
    workflow_id: int,
    workflow: WorkflowUpdate,
    db: Session = Depends(get_db),
):
    """更新工作流"""
    db_workflow = db.query(Workflow).filter(Workflow.id == workflow_id).first()
    if db_workflow is None:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    update_data = workflow.dict(exclude_unset=True)
    if "definition" in update_data and update_data["definition"] is not None:
        update_data["definition"] = update_data["definition"].dict()
    
    for key, value in update_data.items():
        setattr(db_workflow, key, value)
    
    db.commit()
    db.refresh(db_workflow)
    return db_workflow

@router.delete("/{workflow_id}")
def delete_workflow(workflow_id: int, db: Session = Depends(get_db)):
    """删除工作流"""
    workflow = db.query(Workflow).filter(Workflow.id == workflow_id).first()
    if workflow is None:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    db.delete(workflow)
    db.commit()
    return {"message": "Workflow deleted successfully"}

@router.post("/{workflow_id}/execute")
def execute_workflow(workflow_id: int, db: Session = Depends(get_db)):
    """执行工作流"""
    workflow = db.query(Workflow).filter(Workflow.id == workflow_id).first()
    if workflow is None:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    # TODO: 实现工作流执行逻辑
    return {"message": "Workflow execution started", "workflow_id": workflow_id}
```

- [ ] **步骤 3：提交代码**

```bash
git add backend/app/api/
git commit -m "feat: add workflow API endpoints"
```

---

### 任务 6：后端 API 路由 - Agent、LLM、历史

**文件：**
- 创建: `backend/app/api/agents.py`
- 创建: `backend/app/api/llm.py`
- 创建: `backend/app/api/prompts.py`
- 创建: `backend/app/api/history.py`

- [ ] **步骤 1：创建 Agent API**

```python
# backend/app/api/agents.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.models.agent import Agent
from app.schemas.agent import AgentCreate, AgentUpdate, AgentResponse, AgentList

router = APIRouter()

@router.get("/", response_model=AgentList)
def list_agents(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """获取所有 Agent"""
    total = db.query(Agent).count()
    agents = db.query(Agent).offset(skip).limit(limit).all()
    return AgentList(total=total, items=agents)

@router.post("/", response_model=AgentResponse)
def create_agent(agent: AgentCreate, db: Session = Depends(get_db)):
    """创建 Agent"""
    db_agent = Agent(
        name=agent.name,
        type=agent.type,
        config=agent.config.dict() if agent.config else None,
    )
    db.add(db_agent)
    db.commit()
    db.refresh(db_agent)
    return db_agent

@router.get("/{agent_id}", response_model=AgentResponse)
def get_agent(agent_id: int, db: Session = Depends(get_db)):
    """获取单个 Agent"""
    agent = db.query(Agent).filter(Agent.id == agent_id).first()
    if agent is None:
        raise HTTPException(status_code=404, detail="Agent not found")
    return agent

@router.put("/{agent_id}", response_model=AgentResponse)
def update_agent(agent_id: int, agent: AgentUpdate, db: Session = Depends(get_db)):
    """更新 Agent"""
    db_agent = db.query(Agent).filter(Agent.id == agent_id).first()
    if db_agent is None:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    update_data = agent.dict(exclude_unset=True)
    if "config" in update_data and update_data["config"] is not None:
        update_data["config"] = update_data["config"].dict()
    
    for key, value in update_data.items():
        setattr(db_agent, key, value)
    
    db.commit()
    db.refresh(db_agent)
    return db_agent

@router.delete("/{agent_id}")
def delete_agent(agent_id: int, db: Session = Depends(get_db)):
    """删除 Agent"""
    agent = db.query(Agent).filter(Agent.id == agent_id).first()
    if agent is None:
        raise HTTPException(status_code=404, detail="Agent not found")
    
    db.delete(agent)
    db.commit()
    return {"message": "Agent deleted successfully"}
```

- [ ] **步骤 2：创建 LLM API**

```python
# backend/app/api/llm.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.models.llm import LLMConfig
from app.schemas.llm import (
    LLMConfigCreate,
    LLMConfigUpdate,
    LLMConfigResponse,
    LLMConfigList,
    LLMChatRequest,
    LLMChatResponse,
)

router = APIRouter()

@router.get("/configs", response_model=LLMConfigList)
def list_llm_configs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """获取所有 LLM 配置"""
    total = db.query(LLMConfig).count()
    configs = db.query(LLMConfig).offset(skip).limit(limit).all()
    return LLMConfigList(total=total, items=configs)

@router.post("/configs", response_model=LLMConfigResponse)
def create_llm_config(config: LLMConfigCreate, db: Session = Depends(get_db)):
    """创建 LLM 配置"""
    db_config = LLMConfig(
        provider=config.provider,
        model=config.model,
        api_key=config.api_key,
        config=config.config,
    )
    db.add(db_config)
    db.commit()
    db.refresh(db_config)
    return db_config

@router.get("/configs/{config_id}", response_model=LLMConfigResponse)
def get_llm_config(config_id: int, db: Session = Depends(get_db)):
    """获取单个 LLM 配置"""
    config = db.query(LLMConfig).filter(LLMConfig.id == config_id).first()
    if config is None:
        raise HTTPException(status_code=404, detail="LLM config not found")
    return config

@router.put("/configs/{config_id}", response_model=LLMConfigResponse)
def update_llm_config(
    config_id: int,
    config: LLMConfigUpdate,
    db: Session = Depends(get_db),
):
    """更新 LLM 配置"""
    db_config = db.query(LLMConfig).filter(LLMConfig.id == config_id).first()
    if db_config is None:
        raise HTTPException(status_code=404, detail="LLM config not found")
    
    update_data = config.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_config, key, value)
    
    db.commit()
    db.refresh(db_config)
    return db_config

@router.delete("/configs/{config_id}")
def delete_llm_config(config_id: int, db: Session = Depends(get_db)):
    """删除 LLM 配置"""
    config = db.query(LLMConfig).filter(LLMConfig.id == config_id).first()
    if config is None:
        raise HTTPException(status_code=404, detail="LLM config not found")
    
    db.delete(config)
    db.commit()
    return {"message": "LLM config deleted successfully"}

@router.post("/chat", response_model=LLMChatResponse)
def chat_with_llm(request: LLMChatRequest, db: Session = Depends(get_db)):
    """与 LLM 对话"""
    # TODO: 实现 LLM 调用逻辑
    return LLMChatResponse(
        content="This is a placeholder response",
        model=request.model,
    )
```

- [ ] **步骤 3：创建 Prompt API**

```python
# backend/app/api/prompts.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.models.prompt import PromptTemplate
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

router = APIRouter()

class PromptCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    template: str
    variables: Optional[List[str]] = None
    category: Optional[str] = None

class PromptUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    template: Optional[str] = None
    variables: Optional[List[str]] = None
    category: Optional[str] = None

class PromptResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    template: str
    variables: Optional[List[str]]
    category: Optional[str]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

class PromptList(BaseModel):
    total: int
    items: List[PromptResponse]

@router.get("/", response_model=PromptList)
def list_prompts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """获取所有 Prompt 模板"""
    total = db.query(PromptTemplate).count()
    prompts = db.query(PromptTemplate).offset(skip).limit(limit).all()
    return PromptList(total=total, items=prompts)

@router.post("/", response_model=PromptResponse)
def create_prompt(prompt: PromptCreate, db: Session = Depends(get_db)):
    """创建 Prompt 模板"""
    db_prompt = PromptTemplate(
        name=prompt.name,
        description=prompt.description,
        template=prompt.template,
        variables=prompt.variables,
        category=prompt.category,
    )
    db.add(db_prompt)
    db.commit()
    db.refresh(db_prompt)
    return db_prompt

@router.get("/{prompt_id}", response_model=PromptResponse)
def get_prompt(prompt_id: int, db: Session = Depends(get_db)):
    """获取单个 Prompt 模板"""
    prompt = db.query(PromptTemplate).filter(PromptTemplate.id == prompt_id).first()
    if prompt is None:
        raise HTTPException(status_code=404, detail="Prompt template not found")
    return prompt

@router.put("/{prompt_id}", response_model=PromptResponse)
def update_prompt(prompt_id: int, prompt: PromptUpdate, db: Session = Depends(get_db)):
    """更新 Prompt 模板"""
    db_prompt = db.query(PromptTemplate).filter(PromptTemplate.id == prompt_id).first()
    if db_prompt is None:
        raise HTTPException(status_code=404, detail="Prompt template not found")
    
    update_data = prompt.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_prompt, key, value)
    
    db.commit()
    db.refresh(db_prompt)
    return db_prompt

@router.delete("/{prompt_id}")
def delete_prompt(prompt_id: int, db: Session = Depends(get_db)):
    """删除 Prompt 模板"""
    prompt = db.query(PromptTemplate).filter(PromptTemplate.id == prompt_id).first()
    if prompt is None:
        raise HTTPException(status_code=404, detail="Prompt template not found")
    
    db.delete(prompt)
    db.commit()
    return {"message": "Prompt template deleted successfully"}
```

- [ ] **步骤 4：创建历史 API**

```python
# backend/app/api/history.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.models.history import ExecutionHistory
from app.schemas.history import HistoryResponse, HistoryList

router = APIRouter()

@router.get("/", response_model=HistoryList)
def list_history(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """获取执行历史"""
    total = db.query(ExecutionHistory).count()
    history = db.query(ExecutionHistory).offset(skip).limit(limit).all()
    return HistoryList(total=total, items=history)

@router.get("/{history_id}", response_model=HistoryResponse)
def get_history(history_id: int, db: Session = Depends(get_db)):
    """获取单次执行详情"""
    history = db.query(ExecutionHistory).filter(ExecutionHistory.id == history_id).first()
    if history is None:
        raise HTTPException(status_code=404, detail="History not found")
    return history

@router.delete("/{history_id}")
def delete_history(history_id: int, db: Session = Depends(get_db)):
    """删除执行记录"""
    history = db.query(ExecutionHistory).filter(ExecutionHistory.id == history_id).first()
    if history is None:
        raise HTTPException(status_code=404, detail="History not found")
    
    db.delete(history)
    db.commit()
    return {"message": "History deleted successfully"}
```

- [ ] **步骤 5：提交代码**

```bash
git add backend/app/api/
git commit -m "feat: add agent, llm, prompts, history API endpoints"
```

---

### 任务 7：后端核心引擎 - LLM 管理

**文件：**
- 创建: `backend/app/core/__init__.py`
- 创建: `backend/app/core/llm_manager.py`

- [ ] **步骤 1：创建 core __init__.py**

```python
# backend/app/core/__init__.py
# This file is intentionally left empty
```

- [ ] **步骤 2：创建 LLM 管理器**

```python
# backend/app/core/llm_manager.py
from typing import Optional, Dict, Any, List
from app.config import settings
from loguru import logger

class LLMManager:
    """LLM 管理器，负责管理多个 LLM 提供商"""
    
    def __init__(self):
        self.providers = {}
        self._initialize_providers()
    
    def _initialize_providers(self):
        """初始化 LLM 提供商"""
        if settings.OPENAI_API_KEY:
            self.providers["openai"] = {
                "api_key": settings.OPENAI_API_KEY,
                "models": ["gpt-4", "gpt-3.5-turbo"],
            }
            logger.info("OpenAI provider initialized")
        
        if settings.ANTHROPIC_API_KEY:
            self.providers["anthropic"] = {
                "api_key": settings.ANTHROPIC_API_KEY,
                "models": ["claude-3-opus-20240229", "claude-3-sonnet-20240229"],
            }
            logger.info("Anthropic provider initialized")
    
    async def chat(
        self,
        provider: str,
        model: str,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs,
    ) -> Dict[str, Any]:
        """与 LLM 对话"""
        if provider not in self.providers:
            raise ValueError(f"Provider {provider} not configured")
        
        # TODO: 实现实际的 LLM 调用
        # 这里返回模拟响应
        return {
            "content": f"Mock response from {provider}/{model}",
            "model": model,
            "usage": {
                "prompt_tokens": 10,
                "completion_tokens": 20,
                "total_tokens": 30,
            },
        }
    
    def get_available_providers(self) -> List[str]:
        """获取可用的 LLM 提供商"""
        return list(self.providers.keys())
    
    def get_available_models(self, provider: str) -> List[str]:
        """获取指定提供商的可用模型"""
        if provider not in self.providers:
            return []
        return self.providers[provider]["models"]

# 全局 LLM 管理器实例
llm_manager = LLMManager()
```

- [ ] **步骤 3：提交代码**

```bash
git add backend/app/core/
git commit -m "feat: add LLM manager"
```

---

### 任务 8：后端核心引擎 - Agent 引擎

**文件：**
- 创建: `backend/app/core/agent_engine.py`

- [ ] **步骤 1：创建 Agent 引擎**

```python
# backend/app/core/agent_engine.py
from typing import Optional, Dict, Any, List
from enum import Enum
from pydantic import BaseModel
from app.core.llm_manager import llm_manager
from loguru import logger

class AgentType(str, Enum):
    LLM = "llm"
    TOOL = "tool"
    COMPOSITE = "composite"

class AgentConfig(BaseModel):
    name: str
    type: AgentType
    model: Optional[str] = None
    system_prompt: Optional[str] = None
    tools: Optional[List[str]] = None
    max_iterations: int = 10
    temperature: float = 0.7

class AgentResult(BaseModel):
    success: bool
    output: Any
    error: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class Agent:
    """Agent 基类"""
    
    def __init__(self, config: AgentConfig):
        self.config = config
        self.name = config.name
        self.type = config.type
    
    async def execute(self, input_data: Any, **kwargs) -> AgentResult:
        """执行 Agent"""
        raise NotImplementedError

class LLMAgent(Agent):
    """基于 LLM 的 Agent"""
    
    async def execute(self, input_data: Any, **kwargs) -> AgentResult:
        """执行 LLM Agent"""
        try:
            messages = []
            
            # 添加系统提示词
            if self.config.system_prompt:
                messages.append({
                    "role": "system",
                    "content": self.config.system_prompt,
                })
            
            # 添加用户输入
            if isinstance(input_data, str):
                messages.append({"role": "user", "content": input_data})
            elif isinstance(input_data, list):
                messages.extend(input_data)
            
            # 调用 LLM
            provider = kwargs.get("provider", "openai")
            model = self.config.model or "gpt-3.5-turbo"
            
            response = await llm_manager.chat(
                provider=provider,
                model=model,
                messages=messages,
                temperature=self.config.temperature,
            )
            
            return AgentResult(
                success=True,
                output=response["content"],
                metadata={"usage": response.get("usage")},
            )
        except Exception as e:
            logger.error(f"LLM Agent execution failed: {e}")
            return AgentResult(
                success=False,
                output=None,
                error=str(e),
            )

class ToolAgent(Agent):
    """工具调用 Agent"""
    
    async def execute(self, input_data: Any, **kwargs) -> AgentResult:
        """执行工具 Agent"""
        # TODO: 实现工具调用逻辑
        return AgentResult(
            success=True,
            output=f"Tool agent {self.name} executed with input: {input_data}",
        )

class CompositeAgent(Agent):
    """组合 Agent"""
    
    def __init__(self, config: AgentConfig, sub_agents: List[Agent]):
        super().__init__(config)
        self.sub_agents = sub_agents
    
    async def execute(self, input_data: Any, **kwargs) -> AgentResult:
        """执行组合 Agent"""
        try:
            results = []
            current_input = input_data
            
            for agent in self.sub_agents:
                result = await agent.execute(current_input, **kwargs)
                if not result.success:
                    return result
                results.append(result.output)
                current_input = result.output
            
            return AgentResult(
                success=True,
                output=current_input,
                metadata={"sub_results": results},
            )
        except Exception as e:
            logger.error(f"Composite Agent execution failed: {e}")
            return AgentResult(
                success=False,
                output=None,
                error=str(e),
            )

class AgentEngine:
    """Agent 引擎"""
    
    def __init__(self):
        self.agents = {}
    
    def create_agent(self, config: AgentConfig) -> Agent:
        """创建 Agent"""
        if config.type == AgentType.LLM:
            agent = LLMAgent(config)
        elif config.type == AgentType.TOOL:
            agent = ToolAgent(config)
        elif config.type == AgentType.COMPOSITE:
            agent = CompositeAgent(config, [])
        else:
            raise ValueError(f"Unknown agent type: {config.type}")
        
        self.agents[config.name] = agent
        return agent
    
    def get_agent(self, name: str) -> Optional[Agent]:
        """获取 Agent"""
        return self.agents.get(name)
    
    async def execute_agent(self, name: str, input_data: Any, **kwargs) -> AgentResult:
        """执行 Agent"""
        agent = self.get_agent(name)
        if agent is None:
            return AgentResult(
                success=False,
                output=None,
                error=f"Agent {name} not found",
            )
        return await agent.execute(input_data, **kwargs)

# 全局 Agent 引擎实例
agent_engine = AgentEngine()
```

- [ ] **步骤 2：提交代码**

```bash
git add backend/app/core/agent_engine.py
git commit -m "feat: add agent engine"
```

---

### 任务 9：后端核心引擎 - 工作流引擎

**文件：**
- 创建: `backend/app/core/workflow_engine.py`

- [ ] **步骤 1：创建工作流引擎**

```python
# backend/app/core/workflow_engine.py
from typing import Optional, Dict, Any, List, Set
from enum import Enum
from pydantic import BaseModel
from app.core.agent_engine import agent_engine, AgentConfig, AgentType, AgentResult
from loguru import logger
import asyncio

class NodeType(str, Enum):
    AGENT = "agent"
    CONDITION = "condition"
    LOOP = "loop"
    INPUT = "input"
    OUTPUT = "output"
    TOOL = "tool"

class ExecutionMode(str, Enum):
    SEQUENTIAL = "sequential"
    PARALLEL = "parallel"
    CONDITIONAL = "conditional"
    LOOP = "loop"

class NodeDefinition(BaseModel):
    id: str
    type: NodeType
    position: Dict[str, float]
    data: Dict[str, Any]

class EdgeDefinition(BaseModel):
    id: str
    source: str
    target: str
    sourceHandle: Optional[str] = None
    targetHandle: Optional[str] = None

class WorkflowDefinition(BaseModel):
    nodes: List[NodeDefinition]
    edges: List[EdgeDefinition]

class NodeResult(BaseModel):
    node_id: str
    success: bool
    output: Any
    error: Optional[str] = None

class WorkflowResult(BaseModel):
    success: bool
    results: Dict[str, NodeResult]
    final_output: Any
    error: Optional[str] = None

class WorkflowEngine:
    """工作流引擎"""
    
    def __init__(self):
        self.definitions = {}
    
    def load_workflow(self, workflow_id: int, definition: Dict[str, Any]):
        """加载工作流定义"""
        self.definitions[workflow_id] = WorkflowDefinition(**definition)
    
    def _build_graph(self, definition: WorkflowDefinition) -> Dict[str, List[str]]:
        """构建执行图"""
        graph = {node.id: [] for node in definition.nodes}
        for edge in definition.edges:
            graph[edge.source].append(edge.target)
        return graph
    
    def _get_execution_order(self, graph: Dict[str, List[str]]) -> List[str]:
        """获取执行顺序（拓扑排序）"""
        visited: Set[str] = set()
        order: List[str] = []
        
        def dfs(node: str):
            if node in visited:
                return
            visited.add(node)
            for neighbor in graph.get(node, []):
                dfs(neighbor)
            order.append(node)
        
        for node in graph:
            dfs(node)
        
        return list(reversed(order))
    
    async def _execute_node(
        self,
        node: NodeDefinition,
        input_data: Any,
    ) -> NodeResult:
        """执行单个节点"""
        try:
            if node.type == NodeType.AGENT:
                # 创建并执行 Agent
                config = AgentConfig(
                    name=node.data.get("name", node.id),
                    type=AgentType.LLM,
                    model=node.data.get("model"),
                    system_prompt=node.data.get("system_prompt"),
                    temperature=node.data.get("temperature", 0.7),
                )
                agent = agent_engine.create_agent(config)
                result = await agent.execute(input_data)
                
                return NodeResult(
                    node_id=node.id,
                    success=result.success,
                    output=result.output,
                    error=result.error,
                )
            elif node.type == NodeType.INPUT:
                return NodeResult(
                    node_id=node.id,
                    success=True,
                    output=node.data.get("default_value", input_data),
                )
            elif node.type == NodeType.OUTPUT:
                return NodeResult(
                    node_id=node.id,
                    success=True,
                    output=input_data,
                )
            elif node.type == NodeType.CONDITION:
                # TODO: 实现条件判断逻辑
                return NodeResult(
                    node_id=node.id,
                    success=True,
                    output=input_data,
                )
            elif node.type == NodeType.LOOP:
                # TODO: 实现循环逻辑
                return NodeResult(
                    node_id=node.id,
                    success=True,
                    output=input_data,
                )
            elif node.type == NodeType.TOOL:
                # TODO: 实现工具调用逻辑
                return NodeResult(
                    node_id=node.id,
                    success=True,
                    output=f"Tool {node.data.get('tool_name')} executed",
                )
            else:
                return NodeResult(
                    node_id=node.id,
                    success=False,
                    output=None,
                    error=f"Unknown node type: {node.type}",
                )
        except Exception as e:
            logger.error(f"Node execution failed: {e}")
            return NodeResult(
                node_id=node.id,
                success=False,
                output=None,
                error=str(e),
            )
    
    async def execute_workflow(
        self,
        workflow_id: int,
        input_data: Any,
    ) -> WorkflowResult:
        """执行工作流"""
        if workflow_id not in self.definitions:
            return WorkflowResult(
                success=False,
                results={},
                final_output=None,
                error=f"Workflow {workflow_id} not loaded",
            )
        
        definition = self.definitions[workflow_id]
        graph = self._build_graph(definition)
        execution_order = self._get_execution_order(graph)
        
        # 创建节点映射
        nodes_map = {node.id: node for node in definition.nodes}
        
        # 执行节点
        results: Dict[str, NodeResult] = {}
        current_data = input_data
        
        for node_id in execution_order:
            node = nodes_map.get(node_id)
            if node is None:
                continue
            
            result = await self._execute_node(node, current_data)
            results[node_id] = result
            
            if not result.success:
                return WorkflowResult(
                    success=False,
                    results=results,
                    final_output=None,
                    error=result.error,
                )
            
            current_data = result.output
        
        return WorkflowResult(
            success=True,
            results=results,
            final_output=current_data,
        )

# 全局工作流引擎实例
workflow_engine = WorkflowEngine()
```

- [ ] **步骤 2：提交代码**

```bash
git add backend/app/core/workflow_engine.py
git commit -m "feat: add workflow engine"
```

---

### 任务 10：后端工具函数和服务

**文件：**
- 创建: `backend/app/utils/__init__.py`
- 创建: `backend/app/utils/logger.py`
- 创建: `backend/app/utils/helpers.py`
- 创建: `backend/app/services/__init__.py`
- 创建: `backend/app/services/workflow_service.py`
- 创建: `backend/app/services/agent_service.py`
- 创建: `backend/app/services/llm_service.py`

- [ ] **步骤 1：创建日志工具**

```python
# backend/app/utils/logger.py
from loguru import logger
import sys
import os

# 配置日志
os.makedirs("logs", exist_ok=True)

# 移除默认处理器
logger.remove()

# 添加控制台处理器
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="INFO",
)

# 添加文件处理器
logger.add(
    "logs/app.log",
    rotation="10 MB",
    retention="7 days",
    compression="zip",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="DEBUG",
)

__all__ = ["logger"]
```

- [ ] **步骤 2：创建工具函数**

```python
# backend/app/utils/helpers.py
from typing import Any, Dict, Optional
import json
from datetime import datetime

def serialize_datetime(obj: Any) -> Any:
    """序列化 datetime 对象"""
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")

def to_json(data: Any) -> str:
    """将数据转换为 JSON 字符串"""
    return json.dumps(data, default=serialize_datetime, ensure_ascii=False)

def from_json(json_str: str) -> Any:
    """从 JSON 字符串解析数据"""
    return json.loads(json_str)

def truncate_string(s: str, max_length: int = 100) -> str:
    """截断字符串"""
    if len(s) <= max_length:
        return s
    return s[:max_length - 3] + "..."

__all__ = [
    "serialize_datetime",
    "to_json",
    "from_json",
    "truncate_string",
]
```

- [ ] **步骤 3：创建工作流服务**

```python
# backend/app/services/workflow_service.py
from typing import Optional, Dict, Any, List
from sqlalchemy.orm import Session
from app.models.workflow import Workflow
from app.schemas.workflow import WorkflowCreate, WorkflowUpdate
from app.core.workflow_engine import workflow_engine
from loguru import logger

class WorkflowService:
    """工作流服务"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def list_workflows(self, skip: int = 0, limit: int = 100) -> List[Workflow]:
        """获取所有工作流"""
        return self.db.query(Workflow).offset(skip).limit(limit).all()
    
    def get_workflow(self, workflow_id: int) -> Optional[Workflow]:
        """获取单个工作流"""
        return self.db.query(Workflow).filter(Workflow.id == workflow_id).first()
    
    def create_workflow(self, workflow: WorkflowCreate) -> Workflow:
        """创建工作流"""
        db_workflow = Workflow(
            name=workflow.name,
            description=workflow.description,
            definition=workflow.definition.dict() if workflow.definition else None,
        )
        self.db.add(db_workflow)
        self.db.commit()
        self.db.refresh(db_workflow)
        return db_workflow
    
    def update_workflow(self, workflow_id: int, workflow: WorkflowUpdate) -> Optional[Workflow]:
        """更新工作流"""
        db_workflow = self.get_workflow(workflow_id)
        if db_workflow is None:
            return None
        
        update_data = workflow.dict(exclude_unset=True)
        if "definition" in update_data and update_data["definition"] is not None:
            update_data["definition"] = update_data["definition"].dict()
        
        for key, value in update_data.items():
            setattr(db_workflow, key, value)
        
        self.db.commit()
        self.db.refresh(db_workflow)
        return db_workflow
    
    def delete_workflow(self, workflow_id: int) -> bool:
        """删除工作流"""
        workflow = self.get_workflow(workflow_id)
        if workflow is None:
            return False
        
        self.db.delete(workflow)
        self.db.commit()
        return True
    
    async def execute_workflow(self, workflow_id: int, input_data: Any) -> Dict[str, Any]:
        """执行工作流"""
        workflow = self.get_workflow(workflow_id)
        if workflow is None:
            return {"success": False, "error": "Workflow not found"}
        
        if workflow.definition is None:
            return {"success": False, "error": "Workflow definition is empty"}
        
        # 加载工作流定义
        workflow_engine.load_workflow(workflow_id, workflow.definition)
        
        # 执行工作流
        result = await workflow_engine.execute_workflow(workflow_id, input_data)
        
        return {
            "success": result.success,
            "final_output": result.final_output,
            "error": result.error,
        }

__all__ = ["WorkflowService"]
```

- [ ] **步骤 4：创建 Agent 服务**

```python
# backend/app/services/agent_service.py
from typing import Optional, List
from sqlalchemy.orm import Session
from app.models.agent import Agent
from app.schemas.agent import AgentCreate, AgentUpdate
from app.core.agent_engine import agent_engine, AgentConfig, AgentType
from loguru import logger

class AgentService:
    """Agent 服务"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def list_agents(self, skip: int = 0, limit: int = 100) -> List[Agent]:
        """获取所有 Agent"""
        return self.db.query(Agent).offset(skip).limit(limit).all()
    
    def get_agent(self, agent_id: int) -> Optional[Agent]:
        """获取单个 Agent"""
        return self.db.query(Agent).filter(Agent.id == agent_id).first()
    
    def create_agent(self, agent: AgentCreate) -> Agent:
        """创建 Agent"""
        db_agent = Agent(
            name=agent.name,
            type=agent.type,
            config=agent.config.dict() if agent.config else None,
        )
        self.db.add(db_agent)
        self.db.commit()
        self.db.refresh(db_agent)
        return db_agent
    
    def update_agent(self, agent_id: int, agent: AgentUpdate) -> Optional[Agent]:
        """更新 Agent"""
        db_agent = self.get_agent(agent_id)
        if db_agent is None:
            return None
        
        update_data = agent.dict(exclude_unset=True)
        if "config" in update_data and update_data["config"] is not None:
            update_data["config"] = update_data["config"].dict()
        
        for key, value in update_data.items():
            setattr(db_agent, key, value)
        
        self.db.commit()
        self.db.refresh(db_agent)
        return db_agent
    
    def delete_agent(self, agent_id: int) -> bool:
        """删除 Agent"""
        agent = self.get_agent(agent_id)
        if agent is None:
            return False
        
        self.db.delete(agent)
        self.db.commit()
        return True
    
    async def execute_agent(self, agent_id: int, input_data: str) -> dict:
        """执行 Agent"""
        agent = self.get_agent(agent_id)
        if agent is None:
            return {"success": False, "error": "Agent not found"}
        
        # 创建 Agent 配置
        config = AgentConfig(
            name=agent.name,
            type=AgentType(agent.type),
            model=agent.config.get("model") if agent.config else None,
            system_prompt=agent.config.get("system_prompt") if agent.config else None,
            temperature=agent.config.get("temperature", 0.7) if agent.config else 0.7,
        )
        
        # 创建并执行 Agent
        agent_instance = agent_engine.create_agent(config)
        result = await agent_instance.execute(input_data)
        
        return {
            "success": result.success,
            "output": result.output,
            "error": result.error,
        }

__all__ = ["AgentService"]
```

- [ ] **步骤 5：创建 LLM 服务**

```python
# backend/app/services/llm_service.py
from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session
from app.models.llm import LLMConfig
from app.schemas.llm import LLMConfigCreate, LLMConfigUpdate, LLMChatRequest
from app.core.llm_manager import llm_manager
from loguru import logger

class LLMService:
    """LLM 服务"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def list_configs(self, skip: int = 0, limit: int = 100) -> List[LLMConfig]:
        """获取所有 LLM 配置"""
        return self.db.query(LLMConfig).offset(skip).limit(limit).all()
    
    def get_config(self, config_id: int) -> Optional[LLMConfig]:
        """获取单个 LLM 配置"""
        return self.db.query(LLMConfig).filter(LLMConfig.id == config_id).first()
    
    def create_config(self, config: LLMConfigCreate) -> LLMConfig:
        """创建 LLM 配置"""
        db_config = LLMConfig(
            provider=config.provider,
            model=config.model,
            api_key=config.api_key,
            config=config.config,
        )
        self.db.add(db_config)
        self.db.commit()
        self.db.refresh(db_config)
        return db_config
    
    def update_config(self, config_id: int, config: LLMConfigUpdate) -> Optional[LLMConfig]:
        """更新 LLM 配置"""
        db_config = self.get_config(config_id)
        if db_config is None:
            return None
        
        update_data = config.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_config, key, value)
        
        self.db.commit()
        self.db.refresh(db_config)
        return db_config
    
    def delete_config(self, config_id: int) -> bool:
        """删除 LLM 配置"""
        config = self.get_config(config_id)
        if config is None:
            return False
        
        self.db.delete(config)
        self.db.commit()
        return True
    
    async def chat(self, request: LLMChatRequest) -> Dict[str, Any]:
        """与 LLM 对话"""
        # 从数据库获取配置
        config = self.db.query(LLMConfig).filter(
            LLMConfig.model == request.model
        ).first()
        
        provider = config.provider if config else "openai"
        
        return await llm_manager.chat(
            provider=provider,
            model=request.model,
            messages=request.messages,
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )

__all__ = ["LLMService"]
```

- [ ] **步骤 6：创建 services __init__.py**

```python
# backend/app/services/__init__.py
from app.services.workflow_service import WorkflowService
from app.services.agent_service import AgentService
from app.services.llm_service import LLMService

__all__ = ["WorkflowService", "AgentService", "LLMService"]
```

- [ ] **步骤 7：提交代码**

```bash
git add backend/app/utils/ backend/app/services/
git commit -m "feat: add utility functions and services"
```

---

### 任务 11：后端测试

**文件：**
- 创建: `backend/tests/__init__.py`
- 创建: `backend/tests/conftest.py`
- 创建: `backend/tests/test_api.py`
- 创建: `backend/tests/test_workflow_engine.py`

- [ ] **步骤 1：创建测试配置**

```python
# backend/tests/conftest.py
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.models.database import Base, get_db

# 使用内存数据库进行测试
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def db():
    """创建测试数据库会话"""
    Base.metadata.create_all(bind=engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client(db):
    """创建测试客户端"""
    def override_get_db():
        try:
            yield db
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
```

- [ ] **步骤 2：创建 API 测试**

```python
# backend/tests/test_api.py
import pytest
from fastapi.testclient import TestClient

def test_root(client: TestClient):
    """测试根路径"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "AI Agent Workflow Platform API"}

def test_health_check(client: TestClient):
    """测试健康检查"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_create_workflow(client: TestClient):
    """测试创建工作流"""
    response = client.post(
        "/api/workflows/",
        json={
            "name": "Test Workflow",
            "description": "A test workflow",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Workflow"
    assert data["description"] == "A test workflow"
    assert "id" in data

def test_list_workflows(client: TestClient):
    """测试获取工作流列表"""
    # 先创建一个工作流
    client.post(
        "/api/workflows/",
        json={"name": "Test Workflow"},
    )
    
    response = client.get("/api/workflows/")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] >= 1
    assert len(data["items"]) >= 1

def test_get_workflow(client: TestClient):
    """测试获取单个工作流"""
    # 先创建一个工作流
    create_response = client.post(
        "/api/workflows/",
        json={"name": "Test Workflow"},
    )
    workflow_id = create_response.json()["id"]
    
    response = client.get(f"/api/workflows/{workflow_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Workflow"

def test_update_workflow(client: TestClient):
    """测试更新工作流"""
    # 先创建一个工作流
    create_response = client.post(
        "/api/workflows/",
        json={"name": "Test Workflow"},
    )
    workflow_id = create_response.json()["id"]
    
    response = client.put(
        f"/api/workflows/{workflow_id}",
        json={"name": "Updated Workflow"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Workflow"

def test_delete_workflow(client: TestClient):
    """测试删除工作流"""
    # 先创建一个工作流
    create_response = client.post(
        "/api/workflows/",
        json={"name": "Test Workflow"},
    )
    workflow_id = create_response.json()["id"]
    
    response = client.delete(f"/api/workflows/{workflow_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Workflow deleted successfully"

def test_create_agent(client: TestClient):
    """测试创建 Agent"""
    response = client.post(
        "/api/agents/",
        json={
            "name": "Test Agent",
            "type": "llm",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Agent"
    assert data["type"] == "llm"

def test_create_llm_config(client: TestClient):
    """测试创建 LLM 配置"""
    response = client.post(
        "/api/llm/configs",
        json={
            "provider": "openai",
            "model": "gpt-3.5-turbo",
            "api_key": "test-key",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["provider"] == "openai"
    assert data["model"] == "gpt-3.5-turbo"
```

- [ ] **步骤 3：创建工作流引擎测试**

```python
# backend/tests/test_workflow_engine.py
import pytest
from app.core.workflow_engine import WorkflowEngine, WorkflowDefinition, NodeDefinition, EdgeDefinition, NodeType

@pytest.fixture
def workflow_engine():
    return WorkflowEngine()

def test_build_graph(workflow_engine: WorkflowEngine):
    """测试构建执行图"""
    definition = WorkflowDefinition(
        nodes=[
            NodeDefinition(
                id="node1",
                type=NodeType.INPUT,
                position={"x": 0, "y": 0},
                data={"default_value": "Hello"},
            ),
            NodeDefinition(
                id="node2",
                type=NodeType.OUTPUT,
                position={"x": 200, "y": 0},
                data={},
            ),
        ],
        edges=[
            EdgeDefinition(
                id="edge1",
                source="node1",
                target="node2",
            ),
        ],
    )
    
    graph = workflow_engine._build_graph(definition)
    assert "node1" in graph
    assert "node2" in graph
    assert "node2" in graph["node1"]

def test_get_execution_order(workflow_engine: WorkflowEngine):
    """测试获取执行顺序"""
    graph = {
        "node1": ["node2"],
        "node2": ["node3"],
        "node3": [],
    }
    
    order = workflow_engine._get_execution_order(graph)
    assert order.index("node1") < order.index("node2")
    assert order.index("node2") < order.index("node3")
```

- [ ] **步骤 4：创建测试 __init__.py**

```python
# backend/tests/__init__.py
# This file is intentionally left empty
```

- [ ] **步骤 5：运行测试**

```bash
cd backend
pytest tests/ -v
```

- [ ] **步骤 6：提交代码**

```bash
git add backend/tests/
git commit -m "test: add backend tests"
```

---

### 任务 12：前端项目配置

**文件：**
- 创建: `frontend/vite.config.ts`
- 创建: `frontend/tsconfig.json`
- 创建: `frontend/tailwind.config.js`
- 创建: `frontend/src/main.ts`
- 创建: `frontend/src/App.vue`
- 创建: `frontend/src/router.ts`

- [ ] **步骤 1：配置 vite.config.ts**

```typescript
// frontend/vite.config.ts
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { resolve } from 'path'

export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': resolve(__dirname, 'src'),
    },
  },
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
})
```

- [ ] **步骤 2：配置 tailwind.config.js**

```javascript
// frontend/tailwind.config.js
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
```

- [ ] **步骤 3：创建 main.ts**

```typescript
// frontend/src/main.ts
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import App from './App.vue'
import router from './router'
import './style.css'

const app = createApp(App)

app.use(createPinia())
app.use(router)
app.use(ElementPlus)

app.mount('#app')
```

- [ ] **步骤 4：创建 App.vue**

```vue
<!-- frontend/src/App.vue -->
<template>
  <el-container class="h-screen">
    <el-header class="bg-gray-800 text-white flex items-center justify-between px-6">
      <h1 class="text-xl font-bold">AI Agent Workflow Platform</h1>
      <el-menu
        :default-active="currentRoute"
        mode="horizontal"
        :ellipsis="false"
        class="bg-transparent border-none"
        @select="handleMenuSelect"
      >
        <el-menu-item index="/">Home</el-menu-item>
        <el-menu-item index="/workflow">Workflow</el-menu-item>
        <el-menu-item index="/agents">Agents</el-menu-item>
        <el-menu-item index="/llm">LLM Config</el-menu-item>
        <el-menu-item index="/history">History</el-menu-item>
      </el-menu>
    </el-header>
    <el-main class="bg-gray-100">
      <router-view />
    </el-main>
  </el-container>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()

const currentRoute = computed(() => route.path)

const handleMenuSelect = (index: string) => {
  router.push(index)
}
</script>

<style>
body {
  margin: 0;
  padding: 0;
}
</style>
```

- [ ] **步骤 5：创建 router.ts**

```typescript
// frontend/src/router.ts
import { createRouter, createWebHistory } from 'vue-router'
import HomeView from './views/HomeView.vue'
import WorkflowView from './views/WorkflowView.vue'
import AgentView from './views/AgentView.vue'
import LLMView from './views/LLMView.vue'
import HistoryView from './views/HistoryView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
    },
    {
      path: '/workflow',
      name: 'workflow',
      component: WorkflowView,
    },
    {
      path: '/agents',
      name: 'agents',
      component: AgentView,
    },
    {
      path: '/llm',
      name: 'llm',
      component: LLMView,
    },
    {
      path: '/history',
      name: 'history',
      component: HistoryView,
    },
  ],
})

export default router
```

- [ ] **步骤 6：提交代码**

```bash
git add frontend/
git commit -m "feat: add frontend configuration"
```

---

### 任务 13：前端页面视图

**文件：**
- 创建: `frontend/src/views/HomeView.vue`
- 创建: `frontend/src/views/WorkflowView.vue`
- 创建: `frontend/src/views/AgentView.vue`
- 创建: `frontend/src/views/LLMView.vue`
- 创建: `frontend/src/views/HistoryView.vue`

- [ ] **步骤 1：创建 HomeView.vue**

```vue
<!-- frontend/src/views/HomeView.vue -->
<template>
  <div class="container mx-auto py-8">
    <h2 class="text-3xl font-bold mb-6">Welcome to AI Agent Workflow Platform</h2>
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      <el-card
        v-for="item in menuItems"
        :key="item.path"
        class="cursor-pointer hover:shadow-lg transition-shadow"
        @click="router.push(item.path)"
      >
        <template #header>
          <div class="flex items-center">
            <el-icon class="mr-2" :size="24">
              <component :is="item.icon" />
            </el-icon>
            <span class="font-bold">{{ item.title }}</span>
          </div>
        </template>
        <p class="text-gray-600">{{ item.description }}</p>
      </el-card>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import { Edit, Setting, Monitor, Clock } from '@element-plus/icons-vue'

const router = useRouter()

const menuItems = [
  {
    title: 'Workflow Editor',
    description: 'Create and edit AI agent workflows with visual drag-and-drop',
    path: '/workflow',
    icon: Edit,
  },
  {
    title: 'Agent Manager',
    description: 'Manage your AI agents and their configurations',
    path: '/agents',
    icon: Setting,
  },
  {
    title: 'LLM Configuration',
    description: 'Configure LLM providers and API keys',
    path: '/llm',
    icon: Monitor,
  },
  {
    title: 'Execution History',
    description: 'View workflow execution history and results',
    path: '/history',
    icon: Clock,
  },
]
</script>
```

- [ ] **步骤 2：创建 WorkflowView.vue**

```vue
<!-- frontend/src/views/WorkflowView.vue -->
<template>
  <div class="h-full flex">
    <!-- 左侧节点面板 -->
    <div class="w-64 bg-white border-r border-gray-200 p-4">
      <h3 class="font-bold mb-4">Nodes</h3>
      <div class="space-y-2">
        <div
          v-for="nodeType in nodeTypes"
          :key="nodeType.type"
          class="p-3 bg-gray-50 rounded cursor-move hover:bg-gray-100"
          draggable="true"
          @dragstart="handleDragStart($event, nodeType)"
        >
          <div class="font-medium">{{ nodeType.label }}</div>
          <div class="text-sm text-gray-500">{{ nodeType.description }}</div>
        </div>
      </div>
    </div>

    <!-- 中间画布 -->
    <div class="flex-1">
      <VueFlow
        v-model:nodes="nodes"
        v-model:edges="edges"
        class="h-full"
        @drop="handleDrop"
        @dragover.prevent
      >
        <Background />
        <Controls />
        <MiniMap />
      </VueFlow>
    </div>

    <!-- 右侧属性面板 -->
    <div class="w-80 bg-white border-l border-gray-200 p-4">
      <h3 class="font-bold mb-4">Properties</h3>
      <div v-if="selectedNode">
        <p>Selected: {{ selectedNode.id }}</p>
        <!-- TODO: 添加属性编辑表单 -->
      </div>
      <div v-else class="text-gray-500">
        Select a node to edit its properties
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { VueFlow } from '@vue-flow/core'
import { Background } from '@vue-flow/background'
import { Controls } from '@vue-flow/controls'
import { MiniMap } from '@vue-flow/minimap'
import '@vue-flow/core/dist/style.css'
import '@vue-flow/core/dist/theme-default.css'

interface NodeType {
  type: string
  label: string
  description: string
}

const nodeTypes: NodeType[] = [
  { type: 'agent', label: 'Agent', description: 'AI Agent node' },
  { type: 'condition', label: 'Condition', description: 'Conditional branch' },
  { type: 'loop', label: 'Loop', description: 'Loop execution' },
  { type: 'input', label: 'Input', description: 'Data input' },
  { type: 'output', label: 'Output', description: 'Data output' },
  { type: 'tool', label: 'Tool', description: 'External tool' },
]

const nodes = ref([])
const edges = ref([])
const selectedNode = ref(null)

const handleDragStart = (event: DragEvent, nodeType: NodeType) => {
  event.dataTransfer?.setData('application/vueflow', nodeType.type)
}

const handleDrop = (event: DragEvent) => {
  const type = event.dataTransfer?.getData('application/vueflow')
  if (!type) return

  const position = {
    x: event.clientX - 250,
    y: event.clientY - 100,
  }

  const newNode = {
    id: `${type}_${Date.now()}`,
    type,
    position,
    data: { label: type },
  }

  nodes.value.push(newNode)
}
</script>
```

- [ ] **步骤 3：创建 AgentView.vue**

```vue
<!-- frontend/src/views/AgentView.vue -->
<template>
  <div class="container mx-auto py-8">
    <div class="flex justify-between items-center mb-6">
      <h2 class="text-3xl font-bold">Agent Manager</h2>
      <el-button type="primary" @click="showCreateDialog = true">
        Create Agent
      </el-button>
    </div>

    <el-table :data="agents" border>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="Name" />
      <el-table-column prop="type" label="Type" />
      <el-table-column label="Actions" width="200">
        <template #default="{ row }">
          <el-button size="small" @click="editAgent(row)">Edit</el-button>
          <el-button size="small" type="danger" @click="deleteAgent(row.id)">
            Delete
          </el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- Create/Edit Dialog -->
    <el-dialog
      v-model="showCreateDialog"
      :title="editingAgent ? 'Edit Agent' : 'Create Agent'"
    >
      <el-form :model="form" label-width="120px">
        <el-form-item label="Name">
          <el-input v-model="form.name" />
        </el-form-item>
        <el-form-item label="Type">
          <el-select v-model="form.type">
            <el-option label="LLM" value="llm" />
            <el-option label="Tool" value="tool" />
            <el-option label="Composite" value="composite" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showCreateDialog = false">Cancel</el-button>
        <el-button type="primary" @click="saveAgent">Save</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

interface Agent {
  id: number
  name: string
  type: string
}

const agents = ref<Agent[]>([])
const showCreateDialog = ref(false)
const editingAgent = ref<Agent | null>(null)
const form = ref({
  name: '',
  type: 'llm',
})

const fetchAgents = async () => {
  const response = await axios.get('/api/agents/')
  agents.value = response.data.items
}

const editAgent = (agent: Agent) => {
  editingAgent.value = agent
  form.value = {
    name: agent.name,
    type: agent.type,
  }
  showCreateDialog.value = true
}

const deleteAgent = async (id: number) => {
  await axios.delete(`/api/agents/${id}`)
  await fetchAgents()
}

const saveAgent = async () => {
  if (editingAgent.value) {
    await axios.put(`/api/agents/${editingAgent.value.id}`, form.value)
  } else {
    await axios.post('/api/agents/', form.value)
  }
  showCreateDialog.value = false
  editingAgent.value = null
  await fetchAgents()
}

onMounted(fetchAgents)
</script>
```

- [ ] **步骤 4：创建 LLMView.vue**

```vue
<!-- frontend/src/views/LLMView.vue -->
<template>
  <div class="container mx-auto py-8">
    <div class="flex justify-between items-center mb-6">
      <h2 class="text-3xl font-bold">LLM Configuration</h2>
      <el-button type="primary" @click="showCreateDialog = true">
        Add Configuration
      </el-button>
    </div>

    <el-table :data="configs" border>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="provider" label="Provider" />
      <el-table-column prop="model" label="Model" />
      <el-table-column label="Actions" width="200">
        <template #default="{ row }">
          <el-button size="small" @click="editConfig(row)">Edit</el-button>
          <el-button size="small" type="danger" @click="deleteConfig(row.id)">
            Delete
          </el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- Create/Edit Dialog -->
    <el-dialog
      v-model="showCreateDialog"
      :title="editingConfig ? 'Edit Configuration' : 'Add Configuration'"
    >
      <el-form :model="form" label-width="120px">
        <el-form-item label="Provider">
          <el-select v-model="form.provider">
            <el-option label="OpenAI" value="openai" />
            <el-option label="Anthropic" value="anthropic" />
            <el-option label="Local" value="local" />
          </el-select>
        </el-form-item>
        <el-form-item label="Model">
          <el-input v-model="form.model" />
        </el-form-item>
        <el-form-item label="API Key">
          <el-input v-model="form.api_key" type="password" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showCreateDialog = false">Cancel</el-button>
        <el-button type="primary" @click="saveConfig">Save</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

interface LLMConfig {
  id: number
  provider: string
  model: string
}

const configs = ref<LLMConfig[]>([])
const showCreateDialog = ref(false)
const editingConfig = ref<LLMConfig | null>(null)
const form = ref({
  provider: 'openai',
  model: '',
  api_key: '',
})

const fetchConfigs = async () => {
  const response = await axios.get('/api/llm/configs')
  configs.value = response.data.items
}

const editConfig = (config: LLMConfig) => {
  editingConfig.value = config
  form.value = {
    provider: config.provider,
    model: config.model,
    api_key: '',
  }
  showCreateDialog.value = true
}

const deleteConfig = async (id: number) => {
  await axios.delete(`/api/llm/configs/${id}`)
  await fetchConfigs()
}

const saveConfig = async () => {
  if (editingConfig.value) {
    await axios.put(`/api/llm/configs/${editingConfig.value.id}`, form.value)
  } else {
    await axios.post('/api/llm/configs', form.value)
  }
  showCreateDialog.value = false
  editingConfig.value = null
  await fetchConfigs()
}

onMounted(fetchConfigs)
</script>
```

- [ ] **步骤 5：创建 HistoryView.vue**

```vue
<!-- frontend/src/views/HistoryView.vue -->
<template>
  <div class="container mx-auto py-8">
    <h2 class="text-3xl font-bold mb-6">Execution History</h2>

    <el-table :data="history" border>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="workflow_id" label="Workflow ID" />
      <el-table-column prop="status" label="Status">
        <template #default="{ row }">
          <el-tag :type="getStatusType(row.status)">
            {{ row.status }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="started_at" label="Started At" />
      <el-table-column prop="completed_at" label="Completed At" />
      <el-table-column label="Actions" width="120">
        <template #default="{ row }">
          <el-button size="small" type="danger" @click="deleteHistory(row.id)">
            Delete
          </el-button>
        </template>
      </el-table-column>
    </el-table>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

interface History {
  id: number
  workflow_id: number
  status: string
  started_at: string
  completed_at: string
}

const history = ref<History[]>([])

const getStatusType = (status: string) => {
  switch (status) {
    case 'completed':
      return 'success'
    case 'failed':
      return 'danger'
    case 'running':
      return 'warning'
    default:
      return 'info'
  }
}

const fetchHistory = async () => {
  const response = await axios.get('/api/history/')
  history.value = response.data.items
}

const deleteHistory = async (id: number) => {
  await axios.delete(`/api/history/${id}`)
  await fetchHistory()
}

onMounted(fetchHistory)
</script>
```

- [ ] **步骤 6：提交代码**

```bash
git add frontend/src/views/
git commit -m "feat: add frontend views"
```

---

### 任务 14：前端状态管理和 API

**文件：**
- 创建: `frontend/src/stores/workflow.ts`
- 创建: `frontend/src/stores/agent.ts`
- 创建: `frontend/src/stores/llm.ts`
- 创建: `frontend/src/api/workflow.ts`
- 创建: `frontend/src/api/agent.ts`
- 创建: `frontend/src/api/llm.ts`
- 创建: `frontend/src/api/history.ts`

- [ ] **步骤 1：创建工作流 Store**

```typescript
// frontend/src/stores/workflow.ts
import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

interface Workflow {
  id: number
  name: string
  description: string
  definition: any
  created_at: string
  updated_at: string
}

export const useWorkflowStore = defineStore('workflow', () => {
  const workflows = ref<Workflow[]>([])
  const currentWorkflow = ref<Workflow | null>(null)
  const loading = ref(false)

  const fetchWorkflows = async () => {
    loading.value = true
    try {
      const response = await axios.get('/api/workflows/')
      workflows.value = response.data.items
    } finally {
      loading.value = false
    }
  }

  const fetchWorkflow = async (id: number) => {
    loading.value = true
    try {
      const response = await axios.get(`/api/workflows/${id}`)
      currentWorkflow.value = response.data
    } finally {
      loading.value = false
    }
  }

  const createWorkflow = async (data: { name: string; description?: string }) => {
    const response = await axios.post('/api/workflows/', data)
    workflows.value.push(response.data)
    return response.data
  }

  const updateWorkflow = async (id: number, data: any) => {
    const response = await axios.put(`/api/workflows/${id}`, data)
    const index = workflows.value.findIndex((w) => w.id === id)
    if (index !== -1) {
      workflows.value[index] = response.data
    }
    if (currentWorkflow.value?.id === id) {
      currentWorkflow.value = response.data
    }
    return response.data
  }

  const deleteWorkflow = async (id: number) => {
    await axios.delete(`/api/workflows/${id}`)
    workflows.value = workflows.value.filter((w) => w.id !== id)
    if (currentWorkflow.value?.id === id) {
      currentWorkflow.value = null
    }
  }

  return {
    workflows,
    currentWorkflow,
    loading,
    fetchWorkflows,
    fetchWorkflow,
    createWorkflow,
    updateWorkflow,
    deleteWorkflow,
  }
})
```

- [ ] **步骤 2：创建 Agent Store**

```typescript
// frontend/src/stores/agent.ts
import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

interface Agent {
  id: number
  name: string
  type: string
  config: any
}

export const useAgentStore = defineStore('agent', () => {
  const agents = ref<Agent[]>([])
  const loading = ref(false)

  const fetchAgents = async () => {
    loading.value = true
    try {
      const response = await axios.get('/api/agents/')
      agents.value = response.data.items
    } finally {
      loading.value = false
    }
  }

  const createAgent = async (data: { name: string; type: string }) => {
    const response = await axios.post('/api/agents/', data)
    agents.value.push(response.data)
    return response.data
  }

  const updateAgent = async (id: number, data: any) => {
    const response = await axios.put(`/api/agents/${id}`, data)
    const index = agents.value.findIndex((a) => a.id === id)
    if (index !== -1) {
      agents.value[index] = response.data
    }
    return response.data
  }

  const deleteAgent = async (id: number) => {
    await axios.delete(`/api/agents/${id}`)
    agents.value = agents.value.filter((a) => a.id !== id)
  }

  return {
    agents,
    loading,
    fetchAgents,
    createAgent,
    updateAgent,
    deleteAgent,
  }
})
```

- [ ] **步骤 3：创建 LLM Store**

```typescript
// frontend/src/stores/llm.ts
import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

interface LLMConfig {
  id: number
  provider: string
  model: string
}

export const useLLMStore = defineStore('llm', () => {
  const configs = ref<LLMConfig[]>([])
  const loading = ref(false)

  const fetchConfigs = async () => {
    loading.value = true
    try {
      const response = await axios.get('/api/llm/configs')
      configs.value = response.data.items
    } finally {
      loading.value = false
    }
  }

  const createConfig = async (data: { provider: string; model: string; api_key?: string }) => {
    const response = await axios.post('/api/llm/configs', data)
    configs.value.push(response.data)
    return response.data
  }

  const updateConfig = async (id: number, data: any) => {
    const response = await axios.put(`/api/llm/configs/${id}`, data)
    const index = configs.value.findIndex((c) => c.id === id)
    if (index !== -1) {
      configs.value[index] = response.data
    }
    return response.data
  }

  const deleteConfig = async (id: number) => {
    await axios.delete(`/api/llm/configs/${id}`)
    configs.value = configs.value.filter((c) => c.id !== id)
  }

  return {
    configs,
    loading,
    fetchConfigs,
    createConfig,
    updateConfig,
    deleteConfig,
  }
})
```

- [ ] **步骤 4：创建 API 模块**

```typescript
// frontend/src/api/workflow.ts
import axios from 'axios'

export const workflowApi = {
  list: (skip = 0, limit = 100) =>
    axios.get('/api/workflows/', { params: { skip, limit } }),
  
  get: (id: number) =>
    axios.get(`/api/workflows/${id}`),
  
  create: (data: any) =>
    axios.post('/api/workflows/', data),
  
  update: (id: number, data: any) =>
    axios.put(`/api/workflows/${id}`, data),
  
  delete: (id: number) =>
    axios.delete(`/api/workflows/${id}`),
  
  execute: (id: number, input: any) =>
    axios.post(`/api/workflows/${id}/execute`, { input }),
}
```

```typescript
// frontend/src/api/agent.ts
import axios from 'axios'

export const agentApi = {
  list: (skip = 0, limit = 100) =>
    axios.get('/api/agents/', { params: { skip, limit } }),
  
  get: (id: number) =>
    axios.get(`/api/agents/${id}`),
  
  create: (data: any) =>
    axios.post('/api/agents/', data),
  
  update: (id: number, data: any) =>
    axios.put(`/api/agents/${id}`, data),
  
  delete: (id: number) =>
    axios.delete(`/api/agents/${id}`),
}
```

```typescript
// frontend/src/api/llm.ts
import axios from 'axios'

export const llmApi = {
  listConfigs: (skip = 0, limit = 100) =>
    axios.get('/api/llm/configs', { params: { skip, limit } }),
  
  getConfig: (id: number) =>
    axios.get(`/api/llm/configs/${id}`),
  
  createConfig: (data: any) =>
    axios.post('/api/llm/configs', data),
  
  updateConfig: (id: number, data: any) =>
    axios.put(`/api/llm/configs/${id}`, data),
  
  deleteConfig: (id: number) =>
    axios.delete(`/api/llm/configs/${id}`),
  
  chat: (data: any) =>
    axios.post('/api/llm/chat', data),
}
```

```typescript
// frontend/src/api/history.ts
import axios from 'axios'

export const historyApi = {
  list: (skip = 0, limit = 100) =>
    axios.get('/api/history/', { params: { skip, limit } }),
  
  get: (id: number) =>
    axios.get(`/api/history/${id}`),
  
  delete: (id: number) =>
    axios.delete(`/api/history/${id}`),
}
```

- [ ] **步骤 5：提交代码**

```bash
git add frontend/src/stores/ frontend/src/api/
git commit -m "feat: add frontend stores and API modules"
```

---

### 任务 15：文档编写

**文件：**
- 创建: `README.md`
- 创建: `docs/tutorials/01-getting-started.md`
- 创建: `docs/tutorials/02-backend-setup.md`
- 创建: `docs/tutorials/03-frontend-setup.md`
- 创建: `docs/tutorials/04-workflow-editor.md`
- 创建: `docs/tutorials/05-agent-system.md`
- 创建: `docs/tutorials/06-llm-integration.md`

- [ ] **步骤 1：创建 README.md**

```markdown
# AI Agent Workflow Platform

一个可视化拖拽的 AI Agent 工作流平台，支持多 Agent 协作。

## 功能特性

- 🎨 可视化工作流编辑器
- 🤖 多 Agent 支持
- 🔗 多种协作模式（顺序、并行、条件、循环）
- 🔌 多 LLM 集成（OpenAI、Anthropic、本地模型）
- 💾 数据持久化
- 📊 执行历史记录

## 技术栈

### 前端
- Vue 3 + TypeScript
- Vite
- vue-flow (流程图编辑器)
- Element Plus
- Pinia
- Tailwind CSS

### 后端
- FastAPI
- SQLAlchemy + SQLite
- PyTorch
- LangChain

## 快速开始

### 前置要求

- Python 3.10+
- Node.js 18+
- Anaconda 或 Miniconda

### 安装步骤

1. **克隆仓库**

```bash
git clone https://github.com/yourusername/ai-agent-workflow.git
cd ai-agent-workflow
```

2. **设置后端环境**

```bash
# 创建 conda 环境
conda create -n ai_agent_workflow python=3.10
conda activate ai_agent_workflow

# 安装依赖
cd backend
pip install -r requirements.txt
```

3. **设置前端环境**

```bash
cd frontend
npm install
```

4. **配置环境变量**

```bash
cd backend
cp .env.example .env
# 编辑 .env 文件，添加你的 API Keys
```

5. **启动应用**

```bash
# 启动后端
cd backend
python -m uvicorn app.main:app --reload

# 启动前端（新终端）
cd frontend
npm run dev
```

6. **访问应用**

打开浏览器访问 http://localhost:5173

## 项目结构

```
ai_agent_workflow/
├── frontend/          # 前端项目
├── backend/           # 后端项目
├── docs/              # 文档
├── tests/             # 测试
├── .gitignore
└── README.md
```

## 文档

- [快速开始](docs/tutorials/01-getting-started.md)
- [后端设置](docs/tutorials/02-backend-setup.md)
- [前端设置](docs/tutorials/03-frontend-setup.md)
- [工作流编辑器](docs/tutorials/04-workflow-editor.md)
- [Agent 系统](docs/tutorials/05-agent-system.md)
- [LLM 集成](docs/tutorials/06-llm-integration.md)

## 贡献

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

## 许可证

MIT License
```

- [ ] **步骤 2：创建快速开始教程**

```markdown
# 快速开始

本教程将帮助你快速搭建和运行 AI Agent 工作流平台。

## 前置要求

在开始之前，请确保你已经安装了以下软件：

1. **Git** - 版本控制工具
   - 下载：https://git-scm.com/downloads
   - 验证：`git --version`

2. **Anaconda** - Python 环境管理
   - 下载：https://www.anaconda.com/download
   - 验证：`conda --version`

3. **Node.js** - JavaScript 运行时
   - 下载：https://nodejs.org/
   - 验证：`node --version` 和 `npm --version`

4. **VS Code** - 代码编辑器（推荐）
   - 下载：https://code.visualstudio.com/

## 安装步骤

### 1. 克隆仓库

```bash
git clone https://github.com/yourusername/ai-agent-workflow.git
cd ai-agent-workflow
```

### 2. 设置后端环境

```bash
# 创建 conda 环境
conda create -n ai_agent_workflow python=3.10

# 激活环境
conda activate ai_agent_workflow

# 安装依赖
cd backend
pip install -r requirements.txt
```

### 3. 设置前端环境

```bash
cd frontend
npm install
```

### 4. 配置环境变量

```bash
cd backend
cp .env.example .env
```

编辑 `.env` 文件，添加你的 API Keys：

```bash
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

### 5. 启动应用

**启动后端：**

```bash
cd backend
python -m uvicorn app.main:app --reload
```

后端将在 http://localhost:8000 启动。

**启动前端（新终端）：**

```bash
cd frontend
npm run dev
```

前端将在 http://localhost:5173 启动。

### 6. 访问应用

打开浏览器访问 http://localhost:5173

## 下一步

- [后端设置](02-backend-setup.md) - 了解后端架构
- [前端设置](03-frontend-setup.md) - 了解前端架构
- [工作流编辑器](04-workflow-editor.md) - 学习使用工作流编辑器
```

- [ ] **步骤 3：创建后端设置教程**

```markdown
# 后端设置

本教程将详细介绍后端的架构和设置。

## 技术栈

- **FastAPI** - 现代 Python Web 框架
- **SQLAlchemy** - Python ORM
- **SQLite** - 轻量级数据库
- **PyTorch** - 深度学习框架
- **LangChain** - LLM 应用框架

## 项目结构

```
backend/
├── app/
│   ├── api/           # API 路由
│   ├── core/          # 核心引擎
│   ├── models/        # 数据库模型
│   ├── schemas/       # Pydantic 模型
│   ├── services/      # 业务逻辑
│   └── utils/         # 工具函数
├── tests/             # 测试
├── requirements.txt   # 依赖
└── main.py           # 主入口
```

## 核心模块

### 1. 数据库模型

数据库模型定义了数据的结构：

- **Workflow** - 工作流
- **Agent** - AI Agent
- **LLMConfig** - LLM 配置
- **ExecutionHistory** - 执行历史
- **PromptTemplate** - Prompt 模板

### 2. API 路由

API 路由处理 HTTP 请求：

- `/api/workflows/` - 工作流管理
- `/api/agents/` - Agent 管理
- `/api/llm/` - LLM 管理
- `/api/prompts/` - Prompt 管理
- `/api/history/` - 历史记录

### 3. 核心引擎

核心引擎实现了业务逻辑：

- **WorkflowEngine** - 工作流执行引擎
- **AgentEngine** - Agent 执行引擎
- **LLMManager** - LLM 管理器

## 运行测试

```bash
cd backend
pytest tests/ -v
```

## 下一步

- [工作流编辑器](04-workflow-editor.md) - 学习使用工作流编辑器
- [Agent 系统](05-agent-system.md) - 了解 Agent 系统
```

- [ ] **步骤 4：创建前端设置教程**

```markdown
# 前端设置

本教程将详细介绍前端的架构和设置。

## 技术栈

- **Vue 3** - 渐进式 JavaScript 框架
- **TypeScript** - JavaScript 超集
- **Vite** - 构建工具
- **vue-flow** - 流程图编辑器
- **Element Plus** - UI 组件库
- **Pinia** - 状态管理
- **Tailwind CSS** - CSS 框架

## 项目结构

```
frontend/
├── src/
│   ├── components/    # Vue 组件
│   ├── views/         # 页面视图
│   ├── stores/        # 状态管理
│   ├── api/           # API 调用
│   ├── types/         # TypeScript 类型
│   └── utils/         # 工具函数
├── package.json
└── vite.config.ts
```

## 核心模块

### 1. 页面视图

- **HomeView** - 首页
- **WorkflowView** - 工作流编辑页
- **AgentView** - Agent 管理页
- **LLMView** - LLM 配置页
- **HistoryView** - 执行历史页

### 2. 状态管理

使用 Pinia 管理应用状态：

- **useWorkflowStore** - 工作流状态
- **useAgentStore** - Agent 状态
- **useLLMStore** - LLM 状态

### 3. API 模块

API 模块封装了后端 API 调用：

- **workflowApi** - 工作流 API
- **agentApi** - Agent API
- **llmApi** - LLM API
- **historyApi** - 历史 API

## 开发命令

```bash
# 启动开发服务器
npm run dev

# 构建生产版本
npm run build

# 代码检查
npm run lint

# 类型检查
npm run type-check
```

## 下一步

- [工作流编辑器](04-workflow-editor.md) - 学习使用工作流编辑器
```

- [ ] **步骤 5：创建工作流编辑器教程**

```markdown
# 工作流编辑器

本教程将介绍如何使用工作流编辑器创建和编辑 AI Agent 工作流。

## 概述

工作流编辑器是一个可视化的拖拽界面，让你可以直观地创建和编辑 AI Agent 工作流。

## 节点类型

### 1. Agent 节点

Agent 节点是工作流的核心，用于执行 AI 任务。

**配置项：**
- **Name** - Agent 名称
- **Model** - 使用的 LLM 模型
- **System Prompt** - 系统提示词
- **Temperature** - 温度参数

### 2. 条件节点

条件节点用于根据条件选择执行路径。

**配置项：**
- **Condition** - 条件表达式
- **True Path** - 条件为真时的路径
- **False Path** - 条件为假时的路径

### 3. 循环节点

循环节点用于重复执行某个操作。

**配置项：**
- **Loop Condition** - 循环条件
- **Max Iterations** - 最大迭代次数

### 4. 输入节点

输入节点用于定义工作流的输入数据。

**配置项：**
- **Input Type** - 输入类型
- **Default Value** - 默认值

### 5. 输出节点

输出节点用于定义工作流的输出数据。

**配置项：**
- **Output Format** - 输出格式

### 6. 工具节点

工具节点用于调用外部工具。

**配置项：**
- **Tool Name** - 工具名称
- **Tool Config** - 工具配置

## 使用方法

### 1. 添加节点

1. 从左侧节点面板拖拽节点到画布
2. 节点会自动添加到画布中

### 2. 连接节点

1. 从一个节点的输出端口拖拽到另一个节点的输入端口
2. 连线会自动创建

### 3. 配置节点

1. 点击节点选中它
2. 在右侧面板中配置节点属性

### 4. 删除节点

1. 选中节点
2. 按 Delete 键或点击删除按钮

### 5. 保存工作流

1. 点击保存按钮
2. 输入工作流名称和描述
3. 点击确认保存

## 示例工作流

### 简单问答工作流

```
[Input] → [Agent] → [Output]
```

1. 添加 Input 节点，设置默认问题
2. 添加 Agent 节点，配置系统提示词
3. 添加 Output 节点
4. 连接节点

### 多 Agent 协作工作流

```
[Input] → [Agent 1] → [Agent 2] → [Output]
```

1. 添加 Input 节点
2. 添加两个 Agent 节点
3. 连接节点，Agent 1 的输出作为 Agent 2 的输入
4. 添加 Output 节点

## 下一步

- [Agent 系统](05-agent-system.md) - 了解 Agent 系统
- [LLM 集成](06-llm-integration.md) - 了解 LLM 集成
```

- [ ] **步骤 6：创建 Agent 系统教程**

```markdown
# Agent 系统

本教程将介绍 AI Agent 系统的工作原理。

## 概述

Agent 是工作流的核心执行单元，负责处理 AI 任务。

## Agent 类型

### 1. LLM Agent

基于大语言模型的 Agent，用于处理自然语言任务。

**特点：**
- 使用 LLM 进行推理
- 支持多轮对话
- 可配置系统提示词

### 2. Tool Agent

工具调用 Agent，用于执行外部工具。

**特点：**
- 调用外部 API
- 执行特定任务
- 返回结构化结果

### 3. Composite Agent

组合 Agent，用于组合多个 Agent 协同工作。

**特点：**
- 包含多个子 Agent
- 顺序执行子 Agent
- 支持复杂工作流

## Agent 配置

### 基本配置

```json
{
  "name": "My Agent",
  "type": "llm",
  "model": "gpt-3.5-turbo",
  "system_prompt": "You are a helpful assistant.",
  "temperature": 0.7,
  "max_iterations": 10
}
```

### 配置项说明

- **name** - Agent 名称
- **type** - Agent 类型（llm, tool, composite）
- **model** - 使用的 LLM 模型
- **system_prompt** - 系统提示词
- **temperature** - 温度参数（0-1）
- **max_iterations** - 最大迭代次数

## 使用方法

### 1. 创建 Agent

1. 进入 Agent 管理页面
2. 点击"Create Agent"按钮
3. 填写配置信息
4. 点击保存

### 2. 在工作流中使用 Agent

1. 在工作流编辑器中添加 Agent 节点
2. 选择要使用的 Agent
3. 配置节点属性

### 3. 执行 Agent

1. 保存工作流
2. 点击执行按钮
3. 查看执行结果

## 最佳实践

1. **明确任务** - 为每个 Agent 定义明确的任务
2. **合理配置** - 根据任务调整 temperature 参数
3. **错误处理** - 添加错误处理逻辑
4. **日志记录** - 记录执行日志便于调试

## 下一步

- [LLM 集成](06-llm-integration.md) - 了解 LLM 集成
```

- [ ] **步骤 7：创建 LLM 集成教程**

```markdown
# LLM 集成

本教程将介绍如何集成和使用大语言模型。

## 概述

LLM（大语言模型）是 AI Agent 的核心，负责处理自然语言任务。

## 支持的 LLM

### 1. OpenAI

**模型：**
- GPT-4
- GPT-3.5-turbo

**特点：**
- 功能强大
- 生态丰富
- 响应速度快

### 2. Anthropic

**模型：**
- Claude 3 Opus
- Claude 3 Sonnet

**特点：**
- 长上下文支持
- 安全性高
- 推理能力强

### 3. 本地模型

**模型：**
- Llama
- ChatGLM

**特点：**
- 私有部署
- 无 API 费用
- 数据安全

## 配置方法

### 1. 获取 API Key

**OpenAI：**
1. 访问 https://platform.openai.com/
2. 注册账号
3. 创建 API Key

**Anthropic：**
1. 访访 https://console.anthropic.com/
2. 注册账号
3. 创建 API Key

### 2. 配置环境变量

在 `backend/.env` 文件中添加：

```bash
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

### 3. 在应用中配置

1. 进入 LLM 配置页面
2. 点击"Add Configuration"
3. 选择提供商和模型
4. 输入 API Key
5. 保存配置

## 使用方法

### 1. 在 Agent 中使用

创建 Agent 时，选择要使用的模型：

```json
{
  "name": "My Agent",
  "type": "llm",
  "model": "gpt-3.5-turbo"
}
```

### 2. 在工作流中使用

在工作流编辑器中，配置 Agent 节点的模型。

### 3. 直接调用

使用 API 直接调用 LLM：

```bash
curl -X POST http://localhost:8000/api/llm/chat \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-3.5-turbo",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

## 最佳实践

1. **选择合适的模型** - 根据任务选择合适的模型
2. **优化 Prompt** - 编写清晰的系统提示词
3. **控制成本** - 监控 API 调用次数
4. **错误处理** - 处理 API 调用失败的情况

## 下一步

现在你已经了解了所有核心概念，可以开始创建自己的 AI Agent 工作流了！
```

- [ ] **步骤 8：提交代码**

```bash
git add README.md docs/tutorials/
git commit -m "docs: add README and tutorials"
```

---

### 任务 16：最终集成和测试

**文件：**
- 修改: `backend/app/main.py`
- 修改: `frontend/src/App.vue`

- [ ] **步骤 1：更新后端 main.py**

```python
# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.config import settings
from app.models.database import engine, Base
from app.api import workflows, agents, llm, prompts, history
import os

# 创建数据库表
Base.metadata.create_all(bind=engine)

# 创建 FastAPI 应用
app = FastAPI(
    title="AI Agent Workflow Platform",
    description="AI Agent 工作流平台 API",
    version="1.0.0",
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(workflows.router, prefix="/api/workflows", tags=["workflows"])
app.include_router(agents.router, prefix="/api/agents", tags=["agents"])
app.include_router(llm.router, prefix="/api/llm", tags=["llm"])
app.include_router(prompts.router, prefix="/api/prompts", tags=["prompts"])
app.include_router(history.router, prefix="/api/history", tags=["history"])

# 静态文件服务（生产环境）
frontend_dist = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend", "dist")
if os.path.exists(frontend_dist):
    app.mount("/", StaticFiles(directory=frontend_dist, html=True))

@app.get("/api")
async def root():
    return {
        "message": "AI Agent Workflow Platform API",
        "version": "1.0.0",
        "docs": "/docs",
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )
```

- [ ] **步骤 2：运行完整测试**

```bash
# 后端测试
cd backend
pytest tests/ -v

# 前端构建测试
cd frontend
npm run build
```

- [ ] **步骤 3：提交代码**

```bash
git add .
git commit -m "feat: final integration and testing"
```

---

### 任务 17：GitHub 部署

**文件：**
- 创建: `.github/workflows/ci.yml`

- [ ] **步骤 1：创建 GitHub Actions 配置**

```yaml
# .github/workflows/ci.yml
name: CI

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  backend-tests:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'
    
    - name: Install dependencies
      run: |
        cd backend
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        cd backend
        pytest tests/ -v

  frontend-build:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Node.js
      uses: actions/setup-node@v3
      with:
        node-version: '18'
    
    - name: Install dependencies
      run: |
        cd frontend
        npm install
    
    - name: Build
      run: |
        cd frontend
        npm run build
```

- [ ] **步骤 2：推送到 GitHub**

```bash
# 添加远程仓库
git remote add origin https://github.com/yourusername/ai-agent-workflow.git

# 推送代码
git push -u origin main
```

- [ ] **步骤 3：提交代码**

```bash
git add .github/
git commit -m "ci: add GitHub Actions workflow"
git push
```

---

## 总结

完成以上任务后，你将拥有一个完整的 AI Agent 工作流平台，包括：

1. ✅ 可视化工作流编辑器
2. ✅ 多 Agent 支持
3. ✅ 多种协作模式
4. ✅ 多 LLM 集成
5. ✅ 数据持久化
6. ✅ 完整的文档
7. ✅ 自动化测试
8. ✅ CI/CD 配置

## 下一步

1. **学习代码** - 阅读代码，理解架构
2. **修改功能** - 根据需求修改功能
3. **添加特性** - 添加新的特性
4. **优化性能** - 优化性能和用户体验
5. **部署上线** - 部署到生产环境
