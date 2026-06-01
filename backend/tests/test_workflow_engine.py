import pytest
from app.core.workflow_engine import (
    WorkflowEngine,
    WorkflowDefinition,
    NodeDefinition,
    EdgeDefinition,
    NodeType,
)


@pytest.fixture
def workflow_engine():
    return WorkflowEngine()


def test_build_graph(workflow_engine: WorkflowEngine):
    definition = WorkflowDefinition(
        nodes=[
            NodeDefinition(
                id="input1",
                type=NodeType.INPUT,
                position={"x": 0, "y": 0},
                data={"default_value": "hello"},
            ),
            NodeDefinition(
                id="output1",
                type=NodeType.OUTPUT,
                position={"x": 200, "y": 0},
                data={},
            ),
        ],
        edges=[
            EdgeDefinition(id="e1", source="input1", target="output1"),
        ],
    )
    graph = workflow_engine._build_graph(definition)
    assert "input1" in graph
    assert "output1" in graph
    assert graph["input1"] == ["output1"]
    assert graph["output1"] == []


def test_get_execution_order(workflow_engine: WorkflowEngine):
    graph = {
        "node1": ["node2"],
        "node2": ["node3"],
        "node3": [],
    }
    order = workflow_engine._get_execution_order(graph)
    assert order.index("node1") < order.index("node2")
    assert order.index("node2") < order.index("node3")


def test_cycle_detection(workflow_engine: WorkflowEngine):
    graph = {
        "node1": ["node2"],
        "node2": ["node1"],
    }
    with pytest.raises(ValueError, match="循环"):
        workflow_engine._get_execution_order(graph)
