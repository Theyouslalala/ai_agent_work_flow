# 贡献指南

感谢你对 AI Agent Workflow Platform 的关注！本文档将指导你如何参与项目开发。

## 开发环境搭建

### 前置条件

- Git
- Anaconda 或 Miniconda (Python 环境管理)
- Node.js >= 18.0
- npm >= 9.0

### 后端环境

```bash
cd backend
conda create -n ai-agent python=3.11 -y
conda activate ai-agent
pip install -r requirements.txt
cp .env.example .env
# 编辑 .env 填入 API Key
```

### 前端环境

```bash
cd frontend
npm install
```

## 分支管理

- `main` - 稳定发布版本
- `develop` - 开发分支
- `feature/*` - 功能分支
- `fix/*` - 修复分支

## 提交规范

请遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

```
<type>(<scope>): <subject>

<body>

<footer>
```

### 类型 (type)

| 类型 | 说明 |
|------|------|
| feat | 新功能 |
| fix | 修复 Bug |
| docs | 文档更新 |
| style | 代码格式调整（不影响功能） |
| refactor | 重构（非新功能、非修复） |
| test | 测试相关 |
| chore | 构建/工具链变更 |

### 示例

```
feat(workflow): 添加并行执行模式支持
fix(agent): 修复复合 Agent 子 Agent 未找到时的错误处理
docs: 更新 API 接口文档
```

## 代码规范

### Python (后端)

- 遵循 PEP 8 规范
- 使用 Black 格式化代码
- 使用 isort 排序导入
- 行长度限制: 88 字符 (Black 默认)

```bash
# 格式化
black app/ tests/

# 排序导入
isort app/ tests/

# 类型检查
mypy app/
```

### TypeScript/Vue (前端)

- 使用 ESLint 检查代码
- 使用 Prettier 格式化代码
- 使用单引号，不加分号（项目约定）

```bash
# 检查
npm run lint

# 格式化
npm run format
```

## 提交 PR 流程

1. Fork 项目到你的 GitHub
2. 创建功能分支: `git checkout -b feature/your-feature`
3. 编写代码并添加测试
4. 确保所有测试通过
5. 提交代码: `git commit -m "feat: your feature"`
6. 推送到远程: `git push origin feature/your-feature`
7. 创建 Pull Request

## 测试

### 后端测试

```bash
cd backend
conda activate ai-agent
pytest tests/ -v
```

### 前端测试

```bash
cd frontend
npm run test
```

## 问题反馈

- 使用 GitHub Issues 提交 Bug 报告
- 使用 GitHub Discussions 进行功能讨论
- 提交 Bug 时请包含：复现步骤、预期行为、实际行为、环境信息

## 许可证

参与本项目即表示你同意你的贡献将在 [MIT License](LICENSE) 下发布。
