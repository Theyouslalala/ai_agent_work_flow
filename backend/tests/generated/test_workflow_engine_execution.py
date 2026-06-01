import pytest
from unittest.mock import AsyncMock, patch
from app.core.workflow_engine import (
    WorkflowEngine,
    WorkflowDefinition,
    NodeDefinition,
    EdgeDefinition,
    NodeType,
    NodeResult,
    WorkflowResult,
)

@pytest.fixture
def workflow_engine():
    """创建 WorkflowEngine 实例"""
    return WorkflowEngine()

@pytest.fixture
def simple_workflow_definition():
    """创建简单的工作流定义"""
    return {
        "nodes": [
            {
                "id": "input1",
                "type": "input",
                "position": {"x": 0, "y": 0},
                "data": {"default_value": "hello"},
            },
            {
                "id": "output1",
                "type": "output",
                "position": {"x": 200, "y": 0},
                "data": {},
            },
        ],
        "edges": [
            {"id": "e1", "source": "input1", "target": "output1"},
        ],
    }

@pytest.fixture
def agent_workflow_definition():
    """创建包含 Agent 节点的工作流定义"""
    return {
        "nodes": [
            {
                "id": "input1",
                "type": "input",
                "position": {"x": 0, "y": 0},
                "data": {"default_value": "test input"},
            },
            {
                "id": "agent1",
                "type": "agent",
                "position": {"x": 100, "y": 0},
                "data": {
                    "name": "test_agent",
                    "model": "gpt-4",
                    "system_prompt": "You are helpful",
                    "temperature": 0.7,
                },
            },
            {
                "id": "output1",
                "type": "output",
                "position": {"x": 200, "y": 0},
                "data": {},
            },
        ],
        "edges": [
            {"id": "e1", "source": "input1", "target": "agent1"},
            {"id": "e2", "source": "agent1", "target": "output1"},
        ],
    }

class TestWorkflowEngineExecution:
    """WorkflowEngine 执行测试类"""

    def test_load_workflow(self, workflow_engine, simple_workflow_definition):
        """测试加载工作流"""
        workflow_engine.load_workflow(1, simple_workflow_definition)

        assert 1 in workflow_engine.definitions
        definition = workflow_engine.definitions[1]
        assert len(definition.nodes) == 2
        assert len(definition.edges) == 1

    def test_load_workflow_invalid_definition(self, workflow_engine):
        """测试加载无效的工作流定义"""
        invalid_definition = {
            "nodes": "not a list",  # 无效
            "edges": [],
        }

        with pytest.raises(Exception):
            workflow_engine.load_workflow(1, invalid_definition)

    @pytest.mark.asyncio
    async def test_execute_simple_workflow(self, workflow_engine, simple_workflow_definition):
        """测试执行简单的工作流"""
        workflow_engine.load_workflow(1, simple_workflow_definition)

        result = await workflow_engine.execute_workflow(
            workflow_id=1,
            input_data="test input",
        )

        assert result is not None
        assert isinstance(result, WorkflowResult)
        assert result.success is True
        assert result.final_output == "hello"  # 使用默认值
        assert "input1" in result.results
        assert "output1" in result.results

    @pytest.mark.asyncio
    async def test_execute_workflow_not_loaded(self, workflow_engine):
        """测试执行未加载的工作流"""
        result = await workflow_engine.execute_workflow(
            workflow_id=999,
            input_data="test",
        )

        assert result.success is False
        assert "not loaded" in result.error

    @pytest.mark.asyncio
    async def test_execute_workflow_with_agent(self, workflow_engine, agent_workflow_definition):
        """测试执行包含 Agent 的工作流"""
        workflow_engine.load_workflow(2, agent_workflow_definition)

        # Mock Agent 执行
        with patch('app.core.workflow_engine.agent_engine') as mock_engine:
            mock_agent = AsyncMock()
            mock_agent.execute.return_value = NodeResult(
                node_id="agent1",
                success=True,
                output="agent response",
            )
            mock_engine.create_agent.return_value = mock_agent

            result = await workflow_engine.execute_workflow(
                workflow_id=2,
                input_data="test input",
            )

        assert result.success is True
        assert result.final_output == "agent response"

    @pytest.mark.asyncio
    async def test_execute_workflow_node_failure(self, workflow_engine, agent_workflow_definition):
        """测试工作流节点执行失败"""
        workflow_engine.load_workflow(3, agent_workflow_definition)

        # Mock Agent 执行失败
        with patch('app.core.workflow_engine.agent_engine') as mock_engine:
            mock_agent = AsyncMock()
            mock_agent.execute.return_value = NodeResult(
                node_id="agent1",
                success=False,
                output=None,
                error="Agent execution failed",
            )
            mock_engine.create_agent.return_value = mock_agent

            result = await workflow_engine.execute_workflow(
                workflow_id=3,
                input_data="test input",
            )

        assert result.success is False
        assert "Agent execution failed" in result.error

    def test_build_reverse_graph(self, workflow_engine, simple_workflow_definition):
        """测试构建反向图"""
        definition = WorkflowDefinition(**simple_workflow_definition)
        reverse_graph = workflow_engine._build_reverse_graph(definition)

        assert "input1" in reverse_graph
        assert "output1" in reverse_graph
        assert reverse_graph["input1"] == []  # 没有前驱
        assert "input1" in reverse_graph["output1"]  # input1 是 output1 的前驱

    def test_build_reverse_graph_multiple_predecessors(self, workflow_engine):
        """测试构建反向图（多个前驱）"""
        definition = WorkflowDefinition(
            nodes=[
                NodeDefinition(id="a", type=NodeType.INPUT, position={}, data={}),
                NodeDefinition(id="b", type=NodeType.INPUT, position={}, data={}),
                NodeDefinition(id="c", type=NodeType.OUTPUT, position={}, data={}),
            ],
            edges=[
                EdgeDefinition(id="e1", source="a", target="c"),
                EdgeDefinition(id="e2", source="b", target="c"),
            ],
        )

        reverse_graph = workflow_engine._build_reverse_graph(definition)

        assert len(reverse_graph["c"]) == 2
        assert "a" in reverse_graph["c"]
        assert "b" in reverse_graph["c"]

    @pytest.mark.asyncio
    async def test_execute_workflow_multiple_outputs(self, workflow_engine):
        """测试执行有多个终节点的工作流"""
        definition = {
            "nodes": [
                {"id": "input1", "type": "input", "position": {}, "data": {"default_value": "start"}},
                {"id": "output1", "type": "output", "position": {}, "data": {}},
                {"id": "output2", "type": "output", "position": {}, "data": {}},
            ],
            "edges": [
                {"id": "e1", "source": "input1", "target": "output1"},
                {"id": "e2", "source": "input1", "target": "output2"},
            ],
        }

        workflow_engine.load_workflow(4, definition)

        result = await workflow_engine.execute_workflow(
            workflow_id=4,
            input_data="test",
        )

        assert result.success is True
        # 输入节点 default_value 为 "start"，透传到输出
        assert result.final_output == "start"

    @pytest.mark.asyncio
    async def test_execute_workflow_condition_node(self, workflow_engine):
        """测试执行包含条件节点的工作流"""
        definition = {
            "nodes": [
                {"id": "input1", "type": "input", "position": {}, "data": {"default_value": "data"}},
                {"id": "condition1", "type": "condition", "position": {}, "data": {"condition": "true"}},
                {"id": "output1", "type": "output", "position": {}, "data": {}},
            ],
            "edges": [
                {"id": "e1", "source": "input1", "target": "condition1"},
                {"id": "e2", "source": "condition1", "target": "output1"},
            ],
        }

        workflow_engine.load_workflow(5, definition)

        result = await workflow_engine.execute_workflow(
            workflow_id=5,
            input_data="test",
        )

        assert result.success is True
        # 条件节点透传输入数据
        assert result.final_output == "data"

    @pytest.mark.asyncio
    async def test_execute_workflow_loop_node(self, workflow_engine):
        """测试执行包含循环节点的工作流"""
        definition = {
            "nodes": [
                {"id": "input1", "type": "input", "position": {}, "data": {"default_value": "data"}},
                {"id": "loop1", "type": "loop", "position": {}, "data": {"max_iterations": 5}},
                {"id": "output1", "type": "output", "position": {}, "data": {}},
            ],
            "edges": [
                {"id": "e1", "source": "input1", "target": "loop1"},
                {"id": "e2", "source": "loop1", "target": "output1"},
            ],
        }

        workflow_engine.load_workflow(6, definition)

        result = await workflow_engine.execute_workflow(
            workflow_id=6,
            input_data="test",
        )

        assert result.success is True

    @pytest.mark.asyncio
    async def test_execute_workflow_tool_node(self, workflow_engine):
        """测试执行包含工具节点的工作流（未实现）"""
        definition = {
            "nodes": [
                {"id": "input1", "type": "input", "position": {}, "data": {"default_value": "data"}},
                {"id": "tool1", "type": "tool", "position": {}, "data": {"tool_name": "search"}},
                {"id": "output1", "type": "output", "position": {}, "data": {}},
            ],
            "edges": [
                {"id": "e1", "source": "input1", "target": "tool1"},
                {"id": "e2", "source": "tool1", "target": "output1"},
            ],
        }

        workflow_engine.load_workflow(7, definition)

        result = await workflow_engine.execute_workflow(
            workflow_id=7,
            input_data="test",
        )

        # 工具节点未实现，应该失败
        assert result.success is False
        assert "not implemented" in result.error.lower()

    def test_load_workflow_unknown_node_type(self, workflow_engine):
        """测试加载包含未知节点类型的工作流（Pydantic 枚举校验）"""
        from pydantic import ValidationError

        definition = {
            "nodes": [
                {"id": "input1", "type": "input", "position": {}, "data": {"default_value": "data"}},
                {"id": "unknown1", "type": "unknown_type", "position": {}, "data": {}},
                {"id": "output1", "type": "output", "position": {}, "data": {}},
            ],
            "edges": [
                {"id": "e1", "source": "input1", "target": "unknown1"},
                {"id": "e2", "source": "unknown1", "target": "output1"},
            ],
        }

        with pytest.raises(ValidationError):
            workflow_engine.load_workflow(8, definition)
