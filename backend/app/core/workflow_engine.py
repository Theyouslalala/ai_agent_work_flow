from typing import Optional, Dict, Any, List, Set
from enum import Enum
from pydantic import BaseModel, Field, ConfigDict
from app.core.agent_engine import agent_engine, AgentConfig, AgentType, AgentResult
from loguru import logger


class NodeType(str, Enum):
    """节点类型枚举"""
    AGENT = "agent"
    CONDITION = "condition"
    LOOP = "loop"
    INPUT = "input"
    OUTPUT = "output"
    TOOL = "tool"


class ExecutionMode(str, Enum):
    """执行模式枚举"""
    SEQUENTIAL = "sequential"
    PARALLEL = "parallel"
    CONDITIONAL = "conditional"
    LOOP = "loop"


class NodeDefinition(BaseModel):
    """节点定义"""
    id: str
    type: NodeType
    position: Dict[str, float]
    data: Dict[str, Any]


class EdgeDefinition(BaseModel):
    """边定义"""
    model_config = ConfigDict(populate_by_name=True)

    id: str
    source: str
    target: str
    source_handle: Optional[str] = Field(None, alias="sourceHandle")
    target_handle: Optional[str] = Field(None, alias="targetHandle")


class WorkflowDefinition(BaseModel):
    """工作流定义"""
    nodes: List[NodeDefinition]
    edges: List[EdgeDefinition]


class NodeResult(BaseModel):
    """节点执行结果"""
    node_id: str
    success: bool
    output: Any
    error: Optional[str] = None


class WorkflowResult(BaseModel):
    """工作流执行结果"""
    success: bool
    results: Dict[str, NodeResult]
    final_output: Any
    error: Optional[str] = None


class WorkflowEngine:
    """工作流引擎"""

    def __init__(self):
        self.definitions: Dict[int, WorkflowDefinition] = {}

    def load_workflow(self, workflow_id: int, definition: Dict[str, Any]):
        """加载工作流定义"""
        self.definitions[workflow_id] = WorkflowDefinition(**definition)

    def _build_graph(self, definition: WorkflowDefinition) -> Dict[str, List[str]]:
        """构建执行图（正向邻接表）"""
        graph = {node.id: [] for node in definition.nodes}
        for edge in definition.edges:
            graph[edge.source].append(edge.target)
        return graph

    def _build_reverse_graph(self, definition: WorkflowDefinition) -> Dict[str, List[str]]:
        """构建反向图（用于查找节点的前驱）"""
        reverse_graph: Dict[str, List[str]] = {node.id: [] for node in definition.nodes}
        for edge in definition.edges:
            reverse_graph[edge.target].append(edge.source)
        return reverse_graph

    def _get_execution_order(self, graph: Dict[str, List[str]]) -> List[str]:
        """获取执行顺序（拓扑排序，带环检测）"""
        visited: Set[str] = set()
        in_stack: Set[str] = set()
        order: List[str] = []

        def dfs(node: str):
            if node in in_stack:
                raise ValueError(f"工作流中存在循环: 节点 {node}")
            if node in visited:
                return
            in_stack.add(node)
            for neighbor in graph.get(node, []):
                dfs(neighbor)
            in_stack.discard(node)
            visited.add(node)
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
                # 简单条件判断：根据输入数据判断
                condition = node.data.get("condition", "true")
                # TODO: 实现更复杂的条件判断逻辑
                return NodeResult(
                    node_id=node.id,
                    success=True,
                    output=input_data,
                )
            elif node.type == NodeType.LOOP:
                # 循环执行
                max_iterations = node.data.get("max_iterations", 10)
                # TODO: 实现循环逻辑
                return NodeResult(
                    node_id=node.id,
                    success=True,
                    output=input_data,
                )
            elif node.type == NodeType.TOOL:
                # 工具节点
                tool_name = node.data.get("tool_name", "unknown")
                # TODO: 实现工具调用逻辑
                return NodeResult(
                    node_id=node.id,
                    success=False,
                    output=None,
                    error=f"Tool node {tool_name} not implemented",
                )
            else:
                return NodeResult(
                    node_id=node.id,
                    success=False,
                    output=None,
                    error=f"Unknown node type: {node.type}",
                )
        except Exception as e:
            logger.error(f"Node execution failed: {e}", exc_info=True)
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
        reverse_graph = self._build_reverse_graph(definition)
        execution_order = self._get_execution_order(graph)

        # 创建节点映射
        nodes_map = {node.id: node for node in definition.nodes}

        # 执行节点，按节点 ID 收集输出
        results: Dict[str, NodeResult] = {}

        for node_id in execution_order:
            node = nodes_map.get(node_id)
            if node is None:
                continue

            # 收集前驱节点的输出作为输入
            predecessors = reverse_graph.get(node_id, [])
            if predecessors:
                # Fan-in: 将所有前驱输出合并为列表传递
                predecessor_outputs = [
                    results[pred].output
                    for pred in predecessors
                    if pred in results and results[pred].success
                ]
                node_input = predecessor_outputs if len(predecessor_outputs) > 1 else (predecessor_outputs[0] if predecessor_outputs else input_data)
            else:
                # 起始节点使用工作流输入
                node_input = input_data

            result = await self._execute_node(node, node_input)
            results[node_id] = result

            if not result.success:
                return WorkflowResult(
                    success=False,
                    results=results,
                    final_output=None,
                    error=result.error,
                )

        # 最终输出：找到没有后继的节点（终节点）的输出
        terminal_nodes = [n.id for n in definition.nodes if not graph.get(n.id)]
        if terminal_nodes and terminal_nodes[0] in results:
            final_output = results[terminal_nodes[0]].output
        else:
            final_output = None

        return WorkflowResult(
            success=True,
            results=results,
            final_output=final_output,
        )


# 全局工作流引擎实例
workflow_engine = WorkflowEngine()
