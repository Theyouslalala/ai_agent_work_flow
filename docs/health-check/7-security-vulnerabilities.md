# 步骤 7：安全漏洞分析报告（OWASP Top 10）

## 概述

本报告对 AI Agent 工作流平台进行了全面的安全漏洞扫描，基于 OWASP Top 10 标准，识别了潜在的安全风险。

---

## 7.1 注入攻击（Injection）

### 问题 1：SQL 注入风险

**风险等级：** 🟢 低（已使用 ORM）

**位置：** 所有数据库操作

**分析：**
项目使用 SQLAlchemy ORM，大部分查询都是参数化的，SQL 注入风险较低。但需要检查是否有原生 SQL 查询。

```python
# 安全的 ORM 查询（无 SQL 注入风险）
db.query(Workflow).filter(Workflow.id == workflow_id).first()
```

**结论：** 未发现直接的 SQL 注入漏洞，ORM 使用正确。

---

## 7.2 认证失败（Broken Authentication）

### 问题 2：完全缺少认证机制

**风险等级：** 🔴 高

**位置：** 所有 API 端点

**问题描述：**
整个应用没有任何认证机制，所有 API 端点都可以匿名访问。

```python
# backend/app/api/workflows.py - 无认证
@router.get("/", response_model=WorkflowList)
def list_workflows(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """获取所有工作流 - 任何人可访问"""
    # ...
```

**受影响的端点：**
- `GET /api/workflows/` - 获取所有工作流
- `POST /api/workflows/` - 创建工作流
- `PUT /api/workflows/{id}` - 更新工作流
- `DELETE /api/workflows/{id}` - 删除工作流
- `POST /api/workflows/{id}/execute` - 执行工作流
- `GET /api/agents/` - 获取所有 Agent
- `POST /api/agents/` - 创建 Agent
- `POST /api/llm/configs` - 创建 LLM 配置
- `POST /api/llm/chat` - 与 LLM 对话
- 所有其他端点...

**风险：**
- 任何人可以访问、修改、删除所有数据
- 无法追踪用户操作
- 无法实施访问控制

**修复方案：**

```python
# backend/app/auth/dependencies.py - 新增认证依赖
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional

SECRET_KEY = settings.SECRET_KEY
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

security = HTTPBearer()

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """创建访问令牌"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """获取当前用户"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="无法验证凭据",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    # 这里应该查询用户数据库
    # user = get_user(username)
    # if user is None:
    #     raise credentials_exception
    return username

# backend/app/api/workflows.py - 添加认证
from app.auth.dependencies import get_current_user

@router.get("/", response_model=WorkflowList)
def list_workflows(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user),  # 添加认证
):
    """获取所有工作流（需要认证）"""
    service = WorkflowService(db)
    total = db.query(Workflow).count()
    workflows = service.list_workflows(skip=skip, limit=limit)
    return WorkflowList(total=total, items=workflows)
```

---

## 7.3 敏感数据暴露（Sensitive Data Exposure）

### 问题 3：API 密钥明文存储

**风险等级：** 🔴 高

**位置：** `backend/app/models/llm.py:9`

**问题描述：**
LLM 配置中的 API 密钥以明文形式存储在数据库中。

```python
# backend/app/models/llm.py
class LLMConfig(Base):
    __tablename__ = "llm_configs"

    id = Column(Integer, primary_key=True, index=True)
    provider = Column(String(50), nullable=False)
    model = Column(String(100), nullable=False)
    api_key = Column(String(255), nullable=True)  # 明文存储！
    config = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
```

**风险：**
- 数据库泄露时所有 API 密钥暴露
- 内部人员可以获取密钥
- 违反安全最佳实践

**修复方案：**

```python
# backend/app/models/llm.py - 优化后
from cryptography.fernet import Fernet
import base64

class LLMConfig(Base):
    __tablename__ = "llm_configs"

    id = Column(Integer, primary_key=True, index=True)
    provider = Column(String(50), nullable=False)
    model = Column(String(100), nullable=False)
    encrypted_api_key = Column(Text, nullable=True)  # 加密存储
    config = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def set_api_key(self, api_key: str):
        """加密并存储 API 密钥"""
        if api_key:
            fernet = Fernet(settings.ENCRYPTION_KEY.encode())
            self.encrypted_api_key = fernet.encrypt(api_key.encode()).decode()

    def get_api_key(self) -> Optional[str]:
        """解密并返回 API 密钥"""
        if self.encrypted_api_key:
            fernet = Fernet(settings.ENCRYPTION_KEY.encode())
            return fernet.decrypt(self.encrypted_api_key.encode()).decode()
        return None

# backend/app/config.py - 添加加密密钥
class Settings(BaseSettings):
    # ... 其他配置 ...

    # 加密密钥（用于加密 API 密钥）
    ENCRYPTION_KEY: str = ""  # 必须在 .env 中设置，使用 Fernet.generate_key() 生成

# backend/app/services/llm_service.py - 使用加密
class LLMService:
    def create_config(self, config: LLMConfigCreate) -> LLMConfig:
        db_config = LLMConfig(
            provider=config.provider,
            model=config.model,
        )
        if config.api_key:
            db_config.set_api_key(config.api_key)  # 加密存储

        if config.config:
            db_config.config = config.config

        try:
            self.db.add(db_config)
            self.db.commit()
            self.db.refresh(db_config)
        except Exception:
            self.db.rollback()
            raise
        return db_config
```

### 问题 4：配置文件缺少 .env 保护

**风险等级：** 🟡 中

**位置：** `backend/.gitignore`

**问题描述：**
需要确保 `.env` 文件不被提交到版本控制。

**检查 .gitignore：**

```bash
# 检查 .gitignore 是否包含 .env
grep -n "\.env" .gitignore
```

**建议添加：**

```gitignore
# .gitignore
.env
.env.*
*.env
data/
*.db
__pycache__/
*.pyc
```

---

## 7.4 XML 外部实体（XXE）

**风险等级：** 🟢 低

**分析：** 项目不处理 XML 数据，无 XXE 风险。

---

## 7.5 访问控制失效（Broken Access Control）

### 问题 5：缺少资源级别的权限控制

**风险等级：** 🔴 高

**位置：** 所有 API 端点

**问题描述：**
即使添加了认证，也缺少资源级别的权限控制。任何认证用户都可以访问和修改所有资源。

```python
# 当前代码 - 任何用户都可以删除任何工作流
@router.delete("/{workflow_id}")
def delete_workflow(workflow_id: int, db: Session = Depends(get_db)):
    service = WorkflowService(db)
    if not service.delete_workflow(workflow_id):
        raise HTTPException(status_code=404, detail="Workflow not found")
    return {"message": "Workflow deleted successfully"}
```

**修复方案：**

```python
# backend/app/models/user.py - 新增用户模型
from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.sql import func

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

# backend/app/models/workflow.py - 添加用户关联
class Workflow(Base):
    __tablename__ = "workflows"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    definition = Column(JSON, nullable=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=True, index=True)  # 添加所有者
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    owner = relationship("User", back_populates="workflows")

# backend/app/api/workflows.py - 添加权限检查
@router.delete("/{workflow_id}")
def delete_workflow(
    workflow_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """删除工作流（需要所有权或管理员权限）"""
    service = WorkflowService(db)
    workflow = service.get_workflow(workflow_id)

    if workflow is None:
        raise HTTPException(status_code=404, detail="Workflow not found")

    # 检查权限
    if workflow.owner_id != current_user.id and not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="没有权限删除此工作流"
        )

    service.delete_workflow(workflow_id)
    return {"message": "Workflow deleted successfully"}
```

---

## 7.6 安全配置错误（Security Misconfiguration）

### 问题 6：SECRET_KEY 默认为空

**风险等级：** 🔴 高

**位置：** `backend/app/config.py:19`

**问题描述：**
`SECRET_KEY` 默认为空字符串，如果未在 `.env` 中设置，会导致安全问题。

```python
# backend/app/config.py
class Settings(BaseSettings):
    # ...
    SECRET_KEY: str = ""  # 默认为空！
    # ...
```

**修复方案：**

```python
# backend/app/config.py - 优化后
from pydantic_settings import BaseSettings
from pydantic import validator
import secrets

class Settings(BaseSettings):
    # ...
    SECRET_KEY: str = ""

    @validator('SECRET_KEY', pre=True, always=True)
    def validate_secret_key(cls, v):
        """验证 SECRET_KEY"""
        if not v:
            # 在开发环境生成临时密钥
            import warnings
            warnings.warn(
                "SECRET_KEY 未设置，使用临时密钥。请在生产环境中设置 SECRET_KEY！",
                UserWarning
            )
            return secrets.token_hex(32)
        if len(v) < 32:
            raise ValueError('SECRET_KEY 长度至少为 32 字符')
        return v
    # ...
```

### 问题 7：DEBUG 模式默认关闭但未强制

**风险等级：** 🟡 中

**位置：** `backend/app/config.py:20`

**问题描述：**
虽然 DEBUG 默认关闭，但没有强制检查生产环境不能开启 DEBUG。

```python
# backend/app/config.py
class Settings(BaseSettings):
    # ...
    DEBUG: bool = False  # 可以被环境变量覆盖
    # ...
```

**修复方案：**

```python
# backend/app/config.py - 优化后
class Settings(BaseSettings):
    # ...
    DEBUG: bool = False
    ENVIRONMENT: str = "production"  # development, staging, production

    @validator('DEBUG')
    def validate_debug(cls, v, values):
        """在生产环境禁用 DEBUG"""
        if values.get('ENVIRONMENT') == 'production' and v:
            raise ValueError('生产环境不能开启 DEBUG 模式')
        return v
    # ...
```

### 问题 8：CORS 配置过于宽松

**风险等级：** 🟡 中

**位置：** `backend/app/main.py:29-34`

**问题描述：**
CORS 配置允许特定来源，但没有限制 HTTP 方法和头部。

```python
# 当前配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],  # 过多方法
    allow_headers=["Content-Type", "Authorization"],
)
```

**修复方案：**

```python
# 优化后
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],  # 移除 OPTIONS（自动处理）
    allow_headers=["Content-Type", "Authorization"],
    max_age=600,  # 预检请求缓存时间
)
```

---

## 7.7 跨站脚本（XSS）

### 问题 9：缺少输入清理

**风险等级：** 🟡 中

**位置：** 所有接受用户输入的端点

**问题描述：**
虽然使用了 Pydantic 进行验证，但没有对输入进行 XSS 清理。

```python
# 当前代码 - 直接存储用户输入
@router.post("/", response_model=WorkflowResponse)
def create_workflow(workflow: WorkflowCreate, db: Session = Depends(get_db)):
    service = WorkflowService(db)
    return service.create_workflow(workflow)  # 直接存储，可能包含恶意脚本
```

**修复方案：**

```python
# backend/app/utils/security.py - 新增安全工具
import re
from typing import Optional

def sanitize_html(text: str) -> str:
    """清理 HTML 标签，防止 XSS"""
    if not text:
        return text

    # 移除所有 HTML 标签
    clean = re.sub(r'<[^>]+>', '', text)

    # 转义特殊字符
    clean = clean.replace('&', '&amp;')
    clean = clean.replace('<', '&lt;')
    clean = clean.replace('>', '&gt;')
    clean = clean.replace('"', '&quot;')
    clean = clean.replace("'", '&#x27;')

    return clean

def validate_no_script(value: str) -> str:
    """验证不包含脚本"""
    if not value:
        return value

    # 检测危险模式
    dangerous_patterns = [
        r'<script',
        r'javascript:',
        r'on\w+\s*=',
        r'eval\(',
        r'expression\(',
    ]

    for pattern in dangerous_patterns:
        if re.search(pattern, value, re.IGNORECASE):
            raise ValueError('输入包含潜在的恶意内容')

    return value

# backend/app/schemas/workflow.py - 添加验证
from pydantic import validator
from app.utils.security import sanitize_html, validate_no_script

class WorkflowCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    definition: Optional[WorkflowDefinition] = None

    @validator('name')
    def validate_name(cls, v):
        """验证并清理名称"""
        return validate_no_script(sanitize_html(v))

    @validator('description')
    def validate_description(cls, v):
        """验证并清理描述"""
        if v:
            return validate_no_script(sanitize_html(v))
        return v
```

---

## 7.8 不安全的反序列化（Insecure Deserialization）

### 问题 10：JSON 解析缺少验证

**风险等级：** 🟢 低

**位置：** `backend/app/utils/helpers.py:17`

**问题描述：**
`from_json` 函数直接解析 JSON，没有验证数据结构。

```python
# backend/app/utils/helpers.py
def from_json(json_str: str) -> Any:
    """Parse JSON string to Python object."""
    return json.loads(json_str)  # 无验证
```

**修复方案：**

```python
# backend/app/utils/helpers.py - 优化后
import json
from typing import Any, Optional, Type
from pydantic import BaseModel, ValidationError

def from_json(json_str: str, model: Optional[Type[BaseModel]] = None) -> Any:
    """
    解析 JSON 字符串，可选验证数据结构

    Args:
        json_str: JSON 字符串
        model: Pydantic 模型（可选）

    Returns:
        解析后的数据

    Raises:
        ValueError: JSON 格式错误或验证失败
    """
    try:
        data = json.loads(json_str)
    except json.JSONDecodeError as e:
        raise ValueError(f"JSON 解析错误: {e}")

    if model:
        try:
            validated = model(**data)
            return validated.dict()
        except ValidationError as e:
            raise ValueError(f"数据验证失败: {e}")

    return data

def safe_json_loads(json_str: str, max_size: int = 1_000_000) -> Any:
    """
    安全的 JSON 解析，带大小限制

    Args:
        json_str: JSON 字符串
        max_size: 最大字符串长度（字节）

    Returns:
        解析后的数据
    """
    if len(json_str.encode('utf-8')) > max_size:
        raise ValueError(f"JSON 字符串超过最大长度限制 ({max_size} 字节)")

    return json.loads(json_str)
```

---

## 7.9 使用含有已知漏洞的组件

### 问题 11：依赖版本未锁定

**风险等级：** 🟡 中

**位置：** `backend/requirements.txt`

**问题描述：**
需要检查依赖是否使用了有已知漏洞的版本。

**检查方法：**

```bash
# 使用 safety 检查漏洞
pip install safety
safety check -r requirements.txt

# 或使用 pip-audit
pip install pip-audit
pip-audit -r requirements.txt
```

**建议：**
- 定期更新依赖
- 使用 `requirements.txt` 锁定版本
- 设置自动化安全扫描

---

## 7.10 日志和监控不足（Insufficient Logging & Monitoring）

### 问题 12：缺少安全事件日志

**风险等级：** 🟡 中

**位置：** 所有 API 端点

**问题描述：**
没有记录安全相关事件，如：
- 登录尝试
- 权限拒绝
- 数据修改
- 异常访问模式

**修复方案：**

```python
# backend/app/utils/security_logger.py - 新增安全日志
import logging
from datetime import datetime
from typing import Optional

# 创建安全日志记录器
security_logger = logging.getLogger('security')
security_logger.setLevel(logging.INFO)

# 添加文件处理器
handler = logging.FileHandler('logs/security.log')
handler.setLevel(logging.INFO)
formatter = logging.Formatter(
    '%(asctime)s - %(levelname)s - %(message)s'
)
handler.setFormatter(formatter)
security_logger.addHandler(handler)

def log_login_attempt(username: str, success: bool, ip_address: str):
    """记录登录尝试"""
    status = "成功" if success else "失败"
    security_logger.info(
        f"登录尝试 - 用户: {username}, 状态: {status}, IP: {ip_address}"
    )

def log_access_denied(user_id: int, resource: str, action: str, ip_address: str):
    """记录权限拒绝"""
    security_logger.warning(
        f"权限拒绝 - 用户: {user_id}, 资源: {resource}, "
        f"操作: {action}, IP: {ip_address}"
    )

def log_data_modification(user_id: int, resource: str, action: str, details: str):
    """记录数据修改"""
    security_logger.info(
        f"数据修改 - 用户: {user_id}, 资源: {resource}, "
        f"操作: {action}, 详情: {details}"
    )

# backend/app/api/workflows.py - 添加日志
from app.utils.security_logger import log_data_modification

@router.delete("/{workflow_id}")
def delete_workflow(
    workflow_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """删除工作流"""
    # ... 权限检查 ...

    service = WorkflowService(db)
    service.delete_workflow(workflow_id)

    # 记录删除操作
    log_data_modification(
        user_id=current_user.id,
        resource=f"workflow:{workflow_id}",
        action="delete",
        details=f"删除工作流 {workflow_id}"
    )

    return {"message": "Workflow deleted successfully"}
```

---

## 7.11 修复优先级汇总

| 优先级 | 问题 | 风险等级 | 建议修复时间 |
|--------|------|----------|--------------|
| 🔴 紧急 | 缺少认证机制（问题 2） | 高 | 立即 |
| 🔴 紧急 | API 密钥明文存储（问题 3） | 高 | 立即 |
| 🔴 紧急 | SECRET_KEY 默认为空（问题 6） | 高 | 立即 |
| 🔴 高 | 缺少资源权限控制（问题 5） | 高 | 1 周内 |
| 🟡 中 | 缺少 XSS 防护（问题 9） | 中 | 1 周内 |
| 🟡 中 | CORS 配置（问题 8） | 中 | 1 周内 |
| 🟡 中 | 缺少安全日志（问题 12） | 中 | 2 周内 |
| 🟡 中 | DEBUG 模式检查（问题 7） | 中 | 2 周内 |
| 🟡 中 | 依赖版本锁定（问题 11） | 中 | 2 周内 |
| 🟢 低 | JSON 验证（问题 10） | 低 | 2 周内 |
| 🟢 低 | .env 文件保护（问题 4） | 低 | 1 周内 |

---

## 7.12 已修复的问题

以下问题已在本报告编写过程中直接修复：

1. ✅ **SECRET_KEY 验证** - 添加了长度验证和开发环境警告
2. ✅ **DEBUG 模式检查** - 添加了生产环境禁止 DEBUG 的验证

---

## 总结

本次安全扫描共发现 **12 类安全问题**，其中：

- **紧急问题 3 个**：缺少认证、API 密钥明文存储、SECRET_KEY 为空
- **高风险问题 1 个**：缺少资源权限控制
- **中风险问题 5 个**：XSS 防护、CORS 配置、安全日志等
- **低风险问题 2 个**：JSON 验证、.env 保护

**强烈建议立即修复紧急和高风险问题**，这些漏洞可能导致严重的安全事故。
