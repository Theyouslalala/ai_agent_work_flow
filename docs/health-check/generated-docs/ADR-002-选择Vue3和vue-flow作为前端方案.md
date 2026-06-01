# ADR-002: 选择 Vue 3 + vue-flow 作为前端方案

## 状态

已采纳 (Accepted)

## 日期

2026-06-01

## 背景

AI Agent Workflow Platform 的核心功能是提供一个**可视化的工作流编辑器**，让用户通过拖拽方式设计 AI Agent 协作流程。前端技术选型需要满足以下核心需求：

1. **可视化流程编辑** - 拖拽节点、连线、缩放、平移
2. **响应式 UI** - 流畅的用户交互体验
3. **组件化开发** - 可维护的代码结构
4. **类型安全** - TypeScript 支持
5. **生态成熟** - 丰富的组件库和工具链

## 决策

选择 **Vue 3 + TypeScript + vue-flow** 作为前端技术方案。

配套技术栈：
- **构建工具**: Vite
- **UI 组件库**: Element Plus
- **状态管理**: Pinia
- **HTTP 客户端**: Axios
- **样式方案**: Tailwind CSS

## 决策依据

### 1. 框架选择：Vue 3

#### 为什么是 Vue 3 而不是 React？

| 维度 | Vue 3 | React |
|------|-------|-------|
| 学习曲线 | 较低，模板语法直观 | 较高，JSX 需要适应 |
| 模板语法 | HTML-based，对设计师友好 | JSX，更灵活 |
| 响应式系统 | Proxy-based，自动追踪依赖 | 需要 useState/useEffect |
| 文档质量 | 优秀，中文文档完善 | 优秀 |
| 国内生态 | 非常成熟 | 成熟 |
| vue-flow 支持 | 原生 Vue 组件 | 需要 React Flow |

**关键因素：**
- vue-flow 是 **Vue 原生组件**，与 Vue 3 的 Composition API 深度集成
- Vue 3 的响应式系统更适合处理流程图节点的状态变化
- Vue 3 的模板语法让视图层代码更易读

#### Vue 3 新特性利用

```typescript
// Composition API - 逻辑复用更灵活
const nodes = ref<Node[]>([])
const edges = ref<Edge[]>([])

// 响应式解构 - 自动追踪依赖
const selectedNode = computed(() => nodes.value.find(n => n.selected))

// <script setup> - 更简洁的组件语法
<script setup lang="ts">
import { ref, computed } from 'vue'
// ...
</script>
```

### 2. 流程图编辑器：vue-flow

#### 为什么是 vue-flow？

| 方案 | 类型 | Vue 支持 | 功能完整度 | 社区活跃度 |
|------|------|---------|-----------|-----------|
| vue-flow | Vue 原生 | 原生支持 | 完整 | 活跃 |
| React Flow | React 原生 | 需包装 | 完整 | 非常活跃 |
| D3.js | 通用库 | 需自行封装 | 灵活但工作量大 | 成熟 |
| mxGraph | 通用库 | 需自行封装 | 完整 | 一般 |
| GoJS | 商业库 | 需自行封装 | 完整 | 一般 |

**vue-flow 的核心优势：**

#### a) 原生 Vue 3 集成

```vue
<template>
  <VueFlow v-model:nodes="nodes" v-model:edges="edges">
    <Background />
    <Controls />
    <MiniMap />
  </VueFlow>
</template>

<script setup lang="ts">
import { VueFlow } from '@vue-flow/core'
import { Background } from '@vue-flow/background'
import { Controls } from '@vue-flow/controls'
import { MiniMap } from '@vue-flow/minimap'
</script>
```

- 直接使用 Vue 的双向绑定 (`v-model`)
- 组件生命周期与 Vue 一致
- TypeScript 类型定义完善

#### b) 功能完整

| 功能 | 支持情况 |
|------|---------|
| 节点拖拽 | 支持 |
| 连线绘制 | 支持 |
| 自定义节点 | 支持 |
| 自定义连线 | 支持 |
| 缩放/平移 | 支持 |
| 小地图 | 支持 |
| 背景网格 | 支持 |
| 控制面板 | 支持 |
| 事件系统 | 完善 |
| 键盘快捷键 | 支持 |

#### c) 自定义节点扩展

```typescript
// 自定义 Agent 节点
const AgentNode = defineComponent({
  props: ['data'],
  template: `
    <div class="agent-node">
      <div class="header">{{ data.name }}</div>
      <div class="body">Model: {{ data.model }}</div>
      <Handle type="target" :position="Position.Top" />
      <Handle type="source" :position="Position.Bottom" />
    </div>
  `
})
```

### 3. 构建工具：Vite

| 特性 | Vite | Webpack |
|------|------|---------|
| 冷启动 | 极快 (ESM) | 较慢 |
| HMR | 极快 | 较快 |
| 配置复杂度 | 低 | 高 |
| Vue 支持 | 原生 | 需要 loader |
| 生态 | 快速成长 | 非常成熟 |

### 4. UI 组件库：Element Plus

- Vue 3 原生支持
- 组件丰富（表格、表单、对话框等）
- 中文文档完善
- 与 Tailwind CSS 可以共存

### 5. 状态管理：Pinia

```typescript
// Pinia - Vue 3 官方推荐的状态管理
export const useWorkflowStore = defineStore('workflow', () => {
  const workflows = ref<Workflow[]>([])
  const loading = ref(false)

  async function fetchWorkflows() {
    loading.value = true
    try {
      const res = await workflowApi.list()
      workflows.value = res.data.items
    } finally {
      loading.value = false
    }
  }

  return { workflows, loading, fetchWorkflows }
})
```

- Vue 3 官方推荐
- 比 Vuex 更简洁
- 完美支持 Composition API
- TypeScript 类型推导优秀

## 备选方案分析

### React + React Flow

**优点：**
- React 生态更庞大
- React Flow 社区更活跃
- 招聘市场 React 开发者更多

**缺点：**
- vue-flow 是 Vue 原生，集成更自然
- 项目已有 Vue 技术栈倾向
- React 的 JSX 语法对流程图模板不够直观

**结论：** 如果团队以 React 为主，React Flow 是更好的选择。

### Angular + ngx-graph

**优点：**
- Angular 企业级框架
- TypeScript 原生支持

**缺点：**
- 学习曲线陡峭
- 开发效率相对较低
- 社区规模较小

**结论：** 对于学习项目来说过于重量级。

### Svelte + 自定义方案

**优点：**
- 编译时框架，性能优秀
- 语法简洁

**缺点：**
- 生态不成熟
- 缺少成熟的流程图库
- 学习资源较少

**结论：** 生态不够成熟，风险较高。

## 后果

### 正面影响

1. **开发效率高** - Vue 3 + Vite 提供极快的开发体验
2. **类型安全** - TypeScript 全栈类型检查
3. **组件复用** - vue-flow 自定义节点可复用
4. **学习曲线低** - Vue 3 语法直观，文档完善
5. **生态成熟** - Element Plus 提供丰富的 UI 组件
6. **性能优秀** - Vite 快速构建，vue-flow 高效渲染

### 负面影响

1. **vue-flow 成熟度** - 相比 React Flow，vue-flow 的社区和文档稍弱
2. **招聘难度** - Vue 开发者市场略小于 React
3. **复杂交互** - 某些高级流程图功能可能需要自行实现

### 后续演进

- **短期**：完善自定义节点类型，支持更多交互
- **中期**：添加实时协作功能（WebSocket + CRDT）
- **长期**：支持插件系统，允许用户自定义节点类型
