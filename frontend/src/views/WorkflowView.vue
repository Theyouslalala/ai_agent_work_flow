<template>
  <div class="flex h-[calc(100vh-120px)]">
    <!-- Left: Node Panel -->
    <div class="w-48 bg-white border-r border-gray-200 p-4 overflow-y-auto">
      <h3 class="text-sm font-semibold text-gray-600 mb-3">Node Types</h3>
      <div
        v-for="nodeType in nodeTypes"
        :key="nodeType.type"
        class="mb-2 px-3 py-2 bg-gray-50 border border-gray-200 rounded cursor-grab text-sm hover:bg-blue-50 hover:border-blue-300 transition-colors"
        draggable="true"
        @dragstart="onDragStart($event, nodeType.type)"
      >
        {{ nodeType.label }}
      </div>
    </div>

    <!-- Center: VueFlow Canvas -->
    <div class="flex-1">
      <VueFlow
        v-model:nodes="nodes"
        v-model:edges="edges"
        class="w-full h-full"
        @drop="onDrop"
        @dragover="onDragOver"
        @node-click="onNodeClick"
      >
        <Background />
        <Controls />
        <MiniMap />
      </VueFlow>
    </div>

    <!-- Right: Property Panel -->
    <div class="w-64 bg-white border-l border-gray-200 p-4 overflow-y-auto">
      <h3 class="text-sm font-semibold text-gray-600 mb-3">Properties</h3>
      <div v-if="selectedNode">
        <p class="text-sm mb-2"><strong>ID:</strong> {{ selectedNode.id }}</p>
        <p class="text-sm mb-2"><strong>Type:</strong> {{ selectedNode.type }}</p>
        <p class="text-sm mb-2"><strong>Label:</strong> {{ selectedNode.data?.label || '-' }}</p>
      </div>
      <div v-else>
        <p class="text-gray-400 text-sm">Select a node to view its properties.</p>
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
import type { Node, Edge } from '@vue-flow/core'

import '@vue-flow/core/dist/style.css'
import '@vue-flow/core/dist/theme-default.css'

interface NodeType {
  type: string
  label: string
}

const nodeTypes: NodeType[] = [
  { type: 'agent', label: 'Agent' },
  { type: 'condition', label: 'Condition' },
  { type: 'loop', label: 'Loop' },
  { type: 'input', label: 'Input' },
  { type: 'output', label: 'Output' },
  { type: 'tool', label: 'Tool' },
]

const nodes = ref<Node[]>([])
const edges = ref<Edge[]>([])
const selectedNode = ref<Node | null>(null)

let nodeIdCounter = 0

const onDragStart = (event: DragEvent, nodeType: string) => {
  if (event.dataTransfer) {
    event.dataTransfer.setData('application/nodeType', nodeType)
    event.dataTransfer.effectAllowed = 'move'
  }
}

const onDragOver = (event: DragEvent) => {
  event.preventDefault()
  if (event.dataTransfer) {
    event.dataTransfer.dropEffect = 'move'
  }
}

const onDrop = (event: DragEvent) => {
  event.preventDefault()
  const nodeType = event.dataTransfer?.getData('application/nodeType')
  if (!nodeType) return

  const target = event.currentTarget as HTMLElement
  const bounds = target.getBoundingClientRect()
  const position = {
    x: event.clientX - bounds.left,
    y: event.clientY - bounds.top,
  }

  const newNode: Node = {
    id: `node_${nodeIdCounter++}`,
    type: nodeType,
    position,
    data: { label: nodeType.charAt(0).toUpperCase() + nodeType.slice(1) },
  }

  nodes.value.push(newNode)
}

const onNodeClick = ({ node }: { node: Node }) => {
  selectedNode.value = node
}
</script>
