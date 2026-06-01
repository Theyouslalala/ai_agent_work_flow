# 前端环境搭建教程

本教程详细介绍前端项目的结构、配置和运行方式。

## 一、环境要求

- **Node.js** >= 18.0（推荐使用 LTS 版本）
- **npm** >= 9.0

检查你的版本：

```bash
node --version
npm --version
```

如果版本过低，请访问 https://nodejs.org/ 下载最新 LTS 版本。

## 二、技术栈介绍

| 技术 | 版本 | 说明 |
|------|------|------|
| Vue 3 | 3.5+ | 渐进式 JavaScript 框架，用于构建用户界面 |
| TypeScript | 6.0+ | JavaScript 的超集，添加了类型系统 |
| Vite | 8.0+ | 下一代前端构建工具，启动速度极快 |
| vue-flow | 1.48+ | 基于 Vue 的流程图/节点编辑器库 |
| Element Plus | 2.14+ | Vue 3 UI 组件库，提供丰富的预制组件 |
| Pinia | 3.0+ | Vue 官方状态管理库 |
| Tailwind CSS | 4.3+ | 实用优先的 CSS 框架 |
| Axios | 1.16+ | HTTP 请求库，用于调用后端 API |

### 什么是这些技术？

- **Vue 3**：用来构建网页界面的框架，让你可以用组件化的方式开发页面
- **TypeScript**：给 JavaScript 加上了类型检查，让代码更不容易出错
- **Vite**：开发服务器和构建工具，启动快、热更新快
- **vue-flow**：专门用来做流程图编辑器的库，支持拖拽、连线等操作
- **Element Plus**：提供了按钮、表格、对话框等现成的 UI 组件
- **Pinia**：管理全局状态（比如数据列表），让不同组件共享数据
- **Tailwind CSS**：通过组合类名快速写样式，不用写单独的 CSS 文件

## 三、安装依赖

```bash
# 进入前端目录
cd frontend

# 安装所有依赖
npm install
```

如果下载速度慢，可以使用国内镜像：

```bash
# 设置淘宝镜像（只需执行一次）
npm config set registry https://registry.npmmirror.com

# 然后安装
npm install
```

安装完成后，你会看到 `node_modules` 目录，里面是所有安装的依赖包。

## 四、项目结构详解

```
frontend/
├── src/
│   ├── api/                    # API 请求封装
│   │   ├── agent.ts            # Agent 相关请求
│   │   ├── workflow.ts         # 工作流相关请求
│   │   ├── llm.ts              # LLM 配置相关请求
│   │   └── history.ts          # 执行历史相关请求
│   ├── assets/                 # 静态资源（图片、字体等）
│   ├── components/             # 公共可复用组件
│   ├── stores/                 # Pinia 状态管理
│   │   ├── agent.ts            # Agent 状态管理
│   │   ├── workflow.ts         # 工作流状态管理
│   │   └── llm.ts              # LLM 配置状态管理
│   ├── views/                  # 页面视图组件
│   │   ├── HomeView.vue        # 首页
│   │   ├── WorkflowView.vue    # 工作流编辑器页面
│   │   ├── AgentView.vue       # Agent 管理页面
│   │   ├── LLMView.vue         # LLM 配置页面
│   │   └── HistoryView.vue     # 执行历史页面
│   ├── App.vue                 # 根组件（包含导航栏和布局）
│   ├── main.ts                 # 应用入口文件
│   ├── router.ts               # 路由配置
│   └── style.css               # 全局样式
├── index.html                  # HTML 入口文件
├── package.json                # 项目依赖配置
├── tsconfig.json               # TypeScript 配置
├── vite.config.ts              # Vite 构建配置
└── tailwind.config.js          # Tailwind CSS 配置
```

### 各目录职责

**api/**：封装了所有与后端通信的 HTTP 请求。每个文件对应后端的一个功能模块。使用 Axios 发送请求。

**stores/**：使用 Pinia 管理全局状态。比如 `workflow.ts` 管理工作流列表数据，任何组件都可以读取和修改这些数据。

**views/**：每个 `.vue` 文件就是一个页面。Vue 组件由三部分组成：
- `<template>` - HTML 模板，定义页面结构
- `<script setup>` - TypeScript 逻辑代码
- `<style>` - CSS 样式（本项目主要使用 Tailwind CSS）

## 五、路由说明

前端使用 vue-router 管理页面路由，配置在 `src/router.ts` 中：

| 路径 | 页面 | 说明 |
|------|------|------|
| `/` | HomeView | 首页，展示功能入口卡片 |
| `/workflow` | WorkflowView | 工作流可视化编辑器 |
| `/agents` | AgentView | Agent 管理页面 |
| `/llm` | LLMView | LLM 配置管理页面 |
| `/history` | HistoryView | 执行历史查看页面 |

## 六、开发服务器配置

Vite 开发服务器的配置在 `vite.config.ts` 中：

```typescript
export default defineConfig({
  plugins: [vue(), tailwindcss()],
  resolve: {
    alias: {
      '@': resolve(__dirname, 'src'),  // @ 符号指向 src 目录
    },
  },
  server: {
    port: 5173,  // 开发服务器端口
    proxy: {
      '/api': {
        target: 'http://localhost:8000',  // API 请求代理到后端
        changeOrigin: true,
      },
    },
  },
})
```

**代理配置说明**：当前端请求 `/api/xxx` 时，Vite 会自动将请求转发到 `http://localhost:8000/api/xxx`。这样前端和后端可以在不同的端口运行，同时避免跨域问题。

## 七、启动开发服务器

```bash
cd frontend
npm run dev
```

启动成功后，终端会显示：

```
  VITE v8.x.x  ready in xxx ms

  ➜  Local:   http://localhost:5173/
```

打开浏览器访问 http://localhost:5173 即可看到应用。

> **注意**：前端启动后，后端也需要同时运行，否则页面上的数据无法加载。

## 八、构建生产版本

当开发完成后，需要将前端代码构建为静态文件用于部署：

```bash
# 构建生产版本
npm run build
```

构建完成后，会在项目根目录生成 `dist/` 文件夹，里面是编译压缩后的 HTML、CSS 和 JavaScript 文件。

### 预览构建结果

```bash
# 本地预览构建后的文件
npm run preview
```

### 部署

`dist/` 文件夹中的文件可以部署到任何静态文件服务器：

- Nginx
- Apache
- Vercel
- Netlify
- GitHub Pages

## 九、常用开发命令

```bash
# 启动开发服务器
npm run dev

# 构建生产版本
npm run build

# 预览构建结果
npm run preview

# 类型检查
npx vue-tsc --noEmit

# 代码格式检查（如果配置了 ESLint）
npx eslint src/
```

## 十、开发技巧

### 10.1 Vue DevTools

安装浏览器扩展 Vue DevTools，可以在浏览器中调试 Vue 组件的状态。

- Chrome 扩展：搜索 "Vue.js devtools"
- Firefox 扩展：搜索 "Vue.js devtools"

### 10.2 VS Code 推荐扩展

- **Volar** - Vue 3 官方推荐的 VS Code 扩展，提供语法高亮、智能提示等功能
- **TypeScript Vue Plugin (Volar)** - 配合 Volar 使用
- **Tailwind CSS IntelliSense** - Tailwind CSS 类名自动补全
- **ESLint** - 代码规范检查

### 10.3 热更新

Vite 支持热模块替换（HMR），当你修改代码后，浏览器会自动刷新，无需手动刷新页面。

## 十一、下一步

前端环境搭建完成后，继续阅读：

- [工作流编辑器使用教程](04-workflow-editor.md) - 学习使用可视化编辑器
- [Agent 系统教程](05-agent-system.md) - 了解 Agent 的创建和配置
- [LLM 集成教程](06-llm-integration.md) - 配置和使用大语言模型
