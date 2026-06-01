# API 接口文档

> 本文档由代码自动生成。后端启动后也可访问 `http://localhost:8000/docs` 查看 Swagger 交互式文档。

## 基础信息

- **Base URL**: `http://localhost:8000`
- **Content-Type**: `application/json`
- **认证方式**: 无（当前版本未实现认证）

## 通用响应格式

### 成功响应

```json
{
  "id": 1,
  "name": "示例",
  "created_at": "2026-06-01T12:00:00"
}
```

### 列表响应

```json
{
  "total": 10,
  "items": [...]
}
```

### 错误响应

```json
{
  "detail": "错误描述信息"
}
```

---

## 1. 工作流管理 (`/api/workflows`)

### 1.1 获取所有工作流

```
GET /api/workflows/
```

**查询参数:**

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| skip | int | 否 | 0 | 跳过条数 |
| limit | int | 否 | 100 | 返回条数 |

**响应:** `WorkflowList`

```json
{
  "total": 5,
  "items": [
    {
      "id": 1,
      "name": "我的工作流",
      "description": "工作流描述",
      "definition": { "nodes": [...], "edges": [...] },
      "created_at": "2026-06-01T12:00:00",
      "updated_at": null
    }
  ]
}
```

### 1.2 创建工作流

```
POST /api/workflows/
```

**请求体:**

```json
{
  "name": "新工作流",
  "description": "可选描述",
  "definition": {
    "nodes": [
      {
        "id": "node_0",
        "type": "agent",
        "position": { "x": 100, "y": 100 },
        "data": { "name": "Agent1", "model": "gpt-4o" }
      }
    ],
    "edges": [
      {
        "id": "edge_0",
        "source": "node_0",
        "target": "node_1"
      }
    ]
  }
}
```

**响应:** `WorkflowResponse` (200)

### 1.3 获取单个工作流

```
GET /api/workflows/{workflow_id}
```

**路径参数:**

| 参数 | 类型 | 说明 |
|------|------|------|
| workflow_id | int | 工作流 ID |

**响应:** `WorkflowResponse` (200) | 404

### 1.4 更新工作流

```
PUT /api/workflows/{workflow_id}
```

**请求体:** 同创建工作流，所有字段可选

**响应:** `WorkflowResponse` (200) | 404

### 1.5 删除工作流

```
DELETE /api/workflows/{workflow_id}
```

**响应:**

```json
{ "message": "Workflow deleted successfully" }
```

### 1.6 执行工作流

```
POST /api/workflows/{workflow_id}/execute
```

**响应:**

```json
{
  "success": true,
  "final_output": "执行结果",
  "error": null
}
```

---

## 2. Agent 管理 (`/api/agents`)

### 2.1 获取所有 Agent

```
GET /api/agents/
```

**查询参数:** skip, limit (同上)

**响应:** `AgentList`

### 2.2 创建 Agent

```
POST /api/agents/
```

**请求体:**

```json
{
  "name": "我的Agent",
  "type": "llm",
  "config": {
    "model": "gpt-4o",
    "system_prompt": "你是一个助手",
    "temperature": 0.7,
    "max_iterations": 10
  }
}
```

**Agent 类型 (type):**
- `llm` - 基于 LLM 的 Agent
- `tool` - 工具调用 Agent
- `composite` - 组合 Agent

**响应:** `AgentResponse` (200)

### 2.3 获取单个 Agent

```
GET /api/agents/{agent_id}
```

### 2.4 更新 Agent

```
PUT /api/agents/{agent_id}
```

### 2.5 删除 Agent

```
DELETE /api/agents/{agent_id}
```

### 2.6 执行 Agent

```
POST /api/agents/{agent_id}/execute
```

**响应:**

```json
{
  "success": true,
  "output": "Agent 输出结果",
  "error": null
}
```

---

## 3. LLM 配置管理 (`/api/llm`)

### 3.1 获取所有 LLM 配置

```
GET /api/llm/configs
```

### 3.2 创建 LLM 配置

```
POST /api/llm/configs
```

**请求体:**

```json
{
  "provider": "openai",
  "model": "gpt-4o",
  "api_key": "sk-xxx",
  "config": {}
}
```

**Provider 可选值:** `openai`, `anthropic`, `local`

### 3.3 获取单个 LLM 配置

```
GET /api/llm/configs/{config_id}
```

### 3.4 更新 LLM 配置

```
PUT /api/llm/configs/{config_id}
```

### 3.5 删除 LLM 配置

```
DELETE /api/llm/configs/{config_id}
```

### 3.6 与 LLM 对话

```
POST /api/llm/chat
```

**请求体:**

```json
{
  "model": "gpt-4o",
  "messages": [
    { "role": "user", "content": "你好" }
  ],
  "temperature": 0.7,
  "max_tokens": 1000
}
```

**响应:** `LLMChatResponse`

```json
{
  "content": "你好！有什么可以帮你的吗？",
  "model": "gpt-4o",
  "usage": {
    "prompt_tokens": 10,
    "completion_tokens": 20,
    "total_tokens": 30
  }
}
```

---

## 4. Prompt 模板管理 (`/api/prompts`)

### 4.1 获取所有模板

```
GET /api/prompts/
```

### 4.2 创建模板

```
POST /api/prompts/
```

**请求体:**

```json
{
  "name": "翻译模板",
  "description": "将文本翻译为指定语言",
  "template": "请将以下文本翻译为{language}: {text}",
  "variables": ["language", "text"],
  "category": "translation"
}
```

### 4.3 获取单个模板

```
GET /api/prompts/{prompt_id}
```

### 4.4 更新模板

```
PUT /api/prompts/{prompt_id}
```

### 4.5 删除模板

```
DELETE /api/prompts/{prompt_id}
```

---

## 5. 执行历史 (`/api/history`)

### 5.1 获取执行历史

```
GET /api/history/
```

### 5.2 获取单次执行详情

```
GET /api/history/{history_id}
```

### 5.3 删除执行记录

```
DELETE /api/history/{history_id}
```

---

## 6. 系统接口

### 6.1 根路径

```
GET /
```

**响应:** `{ "message": "AI Agent Workflow Platform API" }`

### 6.2 健康检查

```
GET /health
```

**响应:** `{ "status": "healthy" }`

---

## 数据模型参考

### 节点类型 (NodeType)

| 值 | 说明 |
|----|------|
| agent | Agent 节点 |
| condition | 条件判断节点 |
| loop | 循环节点 |
| input | 输入节点 |
| output | 输出节点 |
| tool | 工具节点 |

### 执行状态

| 值 | 说明 |
|----|------|
| running | 执行中 |
| completed | 已完成 |
| failed | 执行失败 |
