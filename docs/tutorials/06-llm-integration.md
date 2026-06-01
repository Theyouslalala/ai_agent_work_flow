# LLM 集成教程

本教程将介绍如何在 AI Agent Workflow Platform 中配置和使用大语言模型（LLM）。

## 一、什么是 LLM？

LLM（Large Language Model，大语言模型）是一种人工智能模型，能够理解和生成自然语言文本。常见的 LLM 包括：

- **GPT-4o** - OpenAI 开发的模型
- **Claude** - Anthropic 开发的模型

在本平台中，LLM 是 Agent 的"大脑"。Agent 通过调用 LLM 来完成文本生成、翻译、分析等任务。

## 二、支持的 LLM 提供商

### 2.1 OpenAI

**官网**：https://openai.com/

**常用模型**：

| 模型 | 说明 |
|------|------|
| gpt-4o | 最新旗舰模型，速度快、能力强 |
| gpt-4 | 上一代旗舰模型 |
| gpt-3.5-turbo | 性价比高的模型，适合简单任务 |

**获取 API Key**：
1. 访问 https://platform.openai.com/
2. 注册并登录账号
3. 进入 API Keys 页面
4. 点击 "Create new secret key"
5. 复制并保存密钥（只显示一次）

### 2.2 Anthropic

**官网**：https://www.anthropic.com/

**常用模型**：

| 模型 | 说明 |
|------|------|
| claude-sonnet-4-20250514 | 最新模型，性能出色 |
| claude-3-opus-20240229 | 高端模型，适合复杂任务 |

**获取 API Key**：
1. 访问 https://console.anthropic.com/
2. 注册并登录账号
3. 进入 API Keys 页面
4. 创建新的 API Key
5. 复制并保存密钥

## 三、配置 LLM

### 3.1 通过 Web 界面配置

1. 点击导航栏的 "LLM Config"
2. 点击 "Create Config" 按钮
3. 填写配置信息：
   - **Provider** - 选择提供商（OpenAI / Anthropic）
   - **Model** - 输入模型名称（如 `gpt-4o`）
   - **API Key** - 输入你的 API 密钥
4. 点击 "Save" 保存

### 3.2 通过环境变量配置

你也可以在后端的 `.env` 文件中配置 API Key：

```env
# OpenAI
OPENAI_API_KEY=sk-你的openai密钥

# Anthropic
ANTHROPIC_API_KEY=sk-ant-你的anthropic密钥
```

配置后重启后端服务生效。

### 3.3 管理 LLM 配置

在 LLM Config 页面，你可以：
- **查看** 所有已配置的 LLM
- **编辑** 修改模型名称或 API Key
- **删除** 移除不需要的配置

## 四、在 Agent 中使用 LLM

### 4.1 配置 Agent 使用 LLM

在工作流编辑器中，为 Agent 节点配置 LLM 相关属性：

- **model** - 模型名称，如 `gpt-4o` 或 `claude-sonnet-4-20250514`
- **temperature** - 温度参数（0-2）
- **system_prompt** - 系统提示词

### 4.2 LLM 调用流程

```
用户输入 -> Agent 接收输入 -> 构建消息列表 -> llm_manager 调用 LLM API -> 获取响应 -> 返回给 Agent
```

后端的 `llm_manager` 负责统一管理 LLM 的调用：

1. 根据配置的 provider 和 model 选择对应的 API
2. 使用对应的 API Key 进行认证
3. 发送消息列表到 LLM
4. 接收并解析响应
5. 返回结果给 Agent

## 五、Prompt 模板

### 5.1 什么是 Prompt 模板？

Prompt 模板是预先定义好的提示词，可以在创建 Agent 时快速使用。模板中可以包含变量占位符，使用时替换为实际值。

### 5.2 使用场景

- 多个 Agent 使用类似的提示词
- 需要标准化的提示词格式
- 方便团队共享和复用提示词

### 5.3 管理 Prompt 模板

通过 API 接口 `/api/prompts` 管理模板：

**创建模板**：
```bash
curl -X POST http://localhost:8000/api/prompts \
  -H "Content-Type: application/json" \
  -d '{
    "name": "翻译助手",
    "content": "你是一个专业的翻译助手。将用户输入的内容翻译成{target_language}。只输出翻译结果。",
    "description": "通用翻译提示词模板"
  }'
```

**获取模板列表**：
```bash
curl http://localhost:8000/api/prompts
```

## 六、模型选择建议

### 6.1 按任务类型选择

| 任务类型 | 推荐模型 | 原因 |
|---------|---------|------|
| 简单对话/问答 | gpt-3.5-turbo | 速度快、成本低 |
| 复杂分析/推理 | gpt-4o / claude-sonnet-4-20250514 | 能力强、准确度高 |
| 创意写作 | gpt-4o / claude-3-opus | 创意性好 |
| 代码生成 | gpt-4o | 代码能力强 |
| 长文档处理 | claude-3-opus | 支持更长的上下文 |

### 6.2 按成本考虑

一般来说，模型越强大，调用成本越高。建议：
- 开发和测试时使用便宜的模型（如 gpt-3.5-turbo）
- 正式运行时根据任务需求选择合适的模型
- 简单任务不需要使用最贵的模型

## 七、API Key 安全注意事项

### 7.1 保护你的 API Key

- **不要**将 API Key 提交到 Git 仓库
- **不要**在前端代码中硬编码 API Key
- **不要**在公共场所分享 API Key
- 使用 `.env` 文件存储，该文件已在 `.gitignore` 中排除

### 7.2 设置使用限额

在 LLM 提供商的控制台中设置使用限额，避免意外的高额费用：
- OpenAI：在 Billing 页面设置 Usage Limits
- Anthropic：在 Account Settings 中设置

### 7.3 监控使用量

定期检查 API 使用量，确保在预算范围内：
- OpenAI：https://platform.openai.com/usage
- Anthropic：在 Console 的 Usage 页面查看

## 八、常见问题

### Q1：API Key 无效怎么办？

1. 检查 API Key 是否正确复制（注意前后不要有空格）
2. 确认 API Key 是否已过期或被撤销
3. 确认账户是否有足够的余额

### Q2：调用 LLM 超时怎么办？

1. 检查网络连接是否正常
2. 确认是否需要使用代理访问 LLM 服务
3. 尝试使用其他模型（某些模型可能暂时不可用）

### Q3：如何切换 LLM 提供商？

在 Agent 节点的配置中修改 `model` 字段即可。例如：
- 从 OpenAI 切换到 Anthropic：将 `gpt-4o` 改为 `claude-sonnet-4-20250514`
- 确保已在 LLM Config 中配置了对应提供商的 API Key

### Q4：响应质量不好怎么办？

1. 优化系统提示词，给出更明确的指令
2. 降低温度参数（temperature），让输出更稳定
3. 尝试使用更强大的模型
4. 在提示词中给出输出示例

## 九、进阶：通过 API 管理 LLM 配置

### 创建配置

```bash
curl -X POST http://localhost:8000/api/llm/configs \
  -H "Content-Type: application/json" \
  -d '{
    "provider": "openai",
    "model": "gpt-4o",
    "api_key": "sk-你的密钥"
  }'
```

### 获取所有配置

```bash
curl http://localhost:8000/api/llm/configs
```

### 更新配置

```bash
curl -X PUT http://localhost:8000/api/llm/configs/1 \
  -H "Content-Type: application/json" \
  -d '{
    "provider": "openai",
    "model": "gpt-4",
    "api_key": "sk-新密钥"
  }'
```

### 删除配置

```bash
curl -X DELETE http://localhost:8000/api/llm/configs/1
```

## 十、下一步

完成所有教程的学习后，你已经掌握了 AI Agent Workflow Platform 的基本使用方法。接下来可以：

- 尝试创建一个完整的多步骤工作流
- 探索不同 Agent 类型的组合使用
- 优化你的 Prompt 提示词
- 查看后端 API 文档（http://localhost:8000/docs）了解更多接口细节
