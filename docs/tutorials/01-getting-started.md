# 快速入门指南

本教程将带你从零开始搭建 AI Agent Workflow Platform 的开发环境。即使你没有任何经验，只要按照步骤操作，也能顺利完成。

## 一、环境准备

在开始之前，你需要安装以下软件：

### 1.1 安装 Git

Git 是版本控制工具，用于管理代码。

**Windows 用户：**

1. 访问 https://git-scm.com/download/win 下载安装包
2. 运行安装程序，一路点击 "Next" 即可
3. 安装完成后，打开命令行（按 `Win + R`，输入 `cmd`），输入以下命令验证：

```bash
git --version
```

如果显示版本号（如 `git version 2.40.0`），说明安装成功。

### 1.2 安装 Anaconda

Anaconda 是 Python 环境管理工具，可以为不同项目创建独立的 Python 环境。

1. 访问 https://www.anaconda.com/download 下载安装包
2. 运行安装程序，建议勾选 "Add Anaconda to my PATH environment variable"
3. 安装完成后，打开 **Anaconda Prompt**（在开始菜单搜索），输入以下命令验证：

```bash
conda --version
```

如果显示版本号，说明安装成功。

### 1.3 安装 Node.js

Node.js 是前端项目的运行环境。

1. 访问 https://nodejs.org/ 下载 **LTS（长期支持版）** 安装包
2. 运行安装程序，一路点击 "Next" 即可
3. 安装完成后，打开命令行，输入以下命令验证：

```bash
node --version
npm --version
```

如果都显示版本号，说明安装成功。

> **提示**：如果 `npm` 命令找不到，尝试重启终端或电脑。

### 1.4 安装 VS Code（推荐）

VS Code 是一款免费的代码编辑器，非常适合开发。

1. 访问 https://code.visualstudio.com/ 下载安装包
2. 运行安装程序
3. 推荐安装以下扩展：
   - **Chinese (Simplified)** - 中文语言包
   - **Python** - Python 语言支持
   - **Volar** - Vue 语言支持
   - **ESLint** - 代码规范检查

## 二、获取项目代码

打开终端（Windows 用户可以用 Anaconda Prompt 或 Git Bash），执行以下命令：

```bash
# 克隆项目到本地
git clone https://github.com/your-username/ai_agent_work_flow.git

# 进入项目目录
cd ai_agent_work_flow
```

> **注意**：将 `your-username` 替换为实际的 GitHub 用户名。

## 三、后端环境配置

### 3.1 创建 Python 环境

```bash
# 创建名为 ai-agent 的 Python 3.11 环境
conda create -n ai-agent python=3.11 -y

# 激活环境
conda activate ai-agent
```

激活后，你会看到终端提示符前面出现了 `(ai-agent)` 字样，表示当前处于该环境中。

### 3.2 安装后端依赖

```bash
# 进入后端目录
cd backend

# 安装所有依赖包
pip install -r requirements.txt
```

安装过程可能需要几分钟，取决于你的网络速度。如果下载速度很慢，可以配置国内镜像源：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 3.3 配置环境变量

```bash
# 复制环境变量模板文件
cp .env.example .env
```

然后用文本编辑器打开 `.env` 文件，修改以下内容：

```env
# 填入你的 OpenAI API Key（如果使用 OpenAI 的模型）
OPENAI_API_KEY=sk-你的openai密钥

# 填入你的 Anthropic API Key（如果使用 Claude 模型）
ANTHROPIC_API_KEY=sk-ant-你的anthropic密钥

# 生成一个随机密钥（可以使用任意字符串）
SECRET_KEY=my_secret_key_12345

# 开启调试模式（开发时使用）
DEBUG=True
```

> **如何获取 API Key？**
> - OpenAI：访问 https://platform.openai.com/api-keys 注册并创建
> - Anthropic：访问 https://console.anthropic.com/ 注册并创建

### 3.4 启动后端服务

```bash
# 确保在 backend 目录下，且已激活 ai-agent 环境
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

如果看到类似以下输出，说明后端启动成功：

```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**不要关闭这个终端**，让它保持运行。接下来打开一个新的终端窗口。

## 四、前端环境配置

在**新的终端窗口**中执行：

### 4.1 安装前端依赖

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install
```

如果 npm 下载速度慢，可以设置淘宝镜像：

```bash
npm config set registry https://registry.npmmirror.com
npm install
```

### 4.2 启动前端开发服务器

```bash
npm run dev
```

如果看到类似以下输出，说明前端启动成功：

```
  VITE v8.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: http://192.168.x.x:5173/
```

## 五、访问应用

打开浏览器（推荐 Chrome），访问：

**http://localhost:5173**

你应该能看到 AI Agent Workflow Platform 的首页，上面有四个功能卡片：
- Workflow Editor - 工作流编辑器
- Agent Manager - Agent 管理
- LLM Config - LLM 配置
- Execution History - 执行历史

恭喜你，项目已经成功运行！

## 六、常见问题排查

### 问题 1：`conda` 命令找不到

**解决方案**：使用 Anaconda Prompt 而不是普通的 cmd 或 PowerShell。在开始菜单搜索 "Anaconda Prompt" 并打开。

### 问题 2：`pip install` 报错 "Permission denied"

**解决方案**：不要使用管理员权限，而是加 `--user` 参数：

```bash
pip install -r requirements.txt --user
```

### 问题 3：后端启动报 "Address already in use"

**解决方案**：端口 8000 被占用了。可以换一个端口：

```bash
python -m uvicorn app.main:app --reload --port 8001
```

同时需要修改前端的代理配置（`frontend/vite.config.ts` 中的 `target` 地址）。

### 问题 4：前端页面显示但数据加载失败

**解决方案**：
1. 确认后端服务正在运行（终端中应该有 Uvicorn 的输出）
2. 访问 http://localhost:8000/health ，如果显示 `{"status": "healthy"}` 说明后端正常
3. 检查浏览器控制台（按 F12）是否有错误信息

### 问题 5：npm install 报错

**解决方案**：

```bash
# 清除缓存后重试
npm cache clean --force
rm -rf node_modules
npm install
```

如果仍然失败，尝试删除 `package-lock.json` 文件后重新安装。

## 七、下一步

环境搭建完成后，你可以继续阅读：

- [后端环境搭建详解](02-backend-setup.md) - 深入了解后端项目结构和配置
- [前端环境搭建详解](03-frontend-setup.md) - 深入了解前端项目结构
- [工作流编辑器使用教程](04-workflow-editor.md) - 学习创建你的第一个工作流
