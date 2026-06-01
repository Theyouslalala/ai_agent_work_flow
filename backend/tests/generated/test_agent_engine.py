import pytest
from app.core.agent_engine import (
    AgentEngine,
    AgentConfig,
    AgentType,
    LLMAgent,
    ToolAgent,
    CompositeAgent,
)


@pytest.fixture
def agent_engine():
    """创建 AgentEngine 实例"""
    return AgentEngine()


@pytest.fixture
def llm_config():
    """创建 LLM Agent 配置"""
    return AgentConfig(
        name="test_llm_agent",
        type=AgentType.LLM,
        model="gpt-4",
        system_prompt="You are a helpful assistant",
        temperature=0.7,
    )


@pytest.fixture
def tool_config():
    """创建 Tool Agent 配置"""
    return AgentConfig(
        name="test_tool_agent",
        type=AgentType.TOOL,
        tools=["search", "calculator"],
    )


@pytest.fixture
def composite_config():
    """创建 Composite Agent 配置"""
    return AgentConfig(
        name="test_composite_agent",
        type=AgentType.COMPOSITE,
        sub_agents=["test_llm_agent", "test_tool_agent"],
    )


class TestAgentEngine:
    """AgentEngine 测试类"""

    def test_create_llm_agent(self, agent_engine, llm_config):
        """测试创建 LLM Agent"""
        agent = agent_engine.create_agent(llm_config)

        assert agent is not None
        assert isinstance(agent, LLMAgent)
        assert agent.name == "test_llm_agent"
        assert agent.type == AgentType.LLM
        assert agent in agent_engine.agents.values()

    def test_create_tool_agent(self, agent_engine, tool_config):
        """测试创建 Tool Agent"""
        agent = agent_engine.create_agent(tool_config)

        assert agent is not None
        assert isinstance(agent, ToolAgent)
        assert agent.name == "test_tool_agent"
        assert agent.type == AgentType.TOOL

    def test_create_composite_agent(self, agent_engine, composite_config, llm_config, tool_config):
        """测试创建 Composite Agent"""
        # 先创建子 Agent
        agent_engine.create_agent(llm_config)
        agent_engine.create_agent(tool_config)

        # 创建组合 Agent
        agent = agent_engine.create_agent(composite_config)

        assert agent is not None
        assert isinstance(agent, CompositeAgent)
        assert agent.name == "test_composite_agent"
        assert agent.type == AgentType.COMPOSITE
        assert len(agent.sub_agents) == 2

    def test_create_agent_unknown_type(self):
        """测试创建未知类型的 Agent（Pydantic 枚举校验）"""
        from pydantic import ValidationError

        with pytest.raises(ValidationError):
            AgentConfig(
                name="unknown_agent",
                type="unknown_type",
            )

    def test_create_agent_duplicate_name(self, agent_engine, llm_config):
        """测试创建重名的 Agent"""
        # 创建第一个 Agent
        agent_engine.create_agent(llm_config)

        # 创建同名 Agent（应该覆盖）
        new_config = AgentConfig(
            name="test_llm_agent",
            type=AgentType.TOOL,
        )
        agent = agent_engine.create_agent(new_config)

        # 验证被覆盖
        assert isinstance(agent, ToolAgent)
        assert len(agent_engine.agents) == 1

    def test_get_agent(self, agent_engine, llm_config):
        """测试获取 Agent"""
        created_agent = agent_engine.create_agent(llm_config)
        retrieved_agent = agent_engine.get_agent("test_llm_agent")

        assert retrieved_agent is not None
        assert retrieved_agent is created_agent

    def test_get_nonexistent_agent(self, agent_engine):
        """测试获取不存在的 Agent"""
        agent = agent_engine.get_agent("nonexistent_agent")
        assert agent is None

    def test_agent_registry(self, agent_engine):
        """测试 Agent 注册表"""
        from app.core.agent_engine import _AGENT_REGISTRY

        assert AgentType.LLM in _AGENT_REGISTRY
        assert AgentType.TOOL in _AGENT_REGISTRY
        assert AgentType.COMPOSITE in _AGENT_REGISTRY
        assert _AGENT_REGISTRY[AgentType.LLM] == LLMAgent
        assert _AGENT_REGISTRY[AgentType.TOOL] == ToolAgent
        assert _AGENT_REGISTRY[AgentType.COMPOSITE] == CompositeAgent

    @pytest.mark.asyncio
    async def test_execute_llm_agent(self, agent_engine, llm_config):
        """测试执行 LLM Agent（mock LLM 调用）"""
        from unittest.mock import patch, AsyncMock

        agent = agent_engine.create_agent(llm_config)

        with patch('app.core.agent_engine.llm_manager') as mock_manager:
            mock_manager.chat = AsyncMock(return_value={
                "content": "Mock response from openai/gpt-4",
                "model": "gpt-4",
                "usage": {"prompt_tokens": 10, "completion_tokens": 20},
            })

            result = await agent.execute("Hello")

        assert result.success is True
        assert result.output is not None
        assert "Mock response" in result.output

    @pytest.mark.asyncio
    async def test_execute_tool_agent(self, agent_engine, tool_config):
        """测试执行 Tool Agent（返回未实现）"""
        agent = agent_engine.create_agent(tool_config)

        result = await agent.execute("Hello")

        assert result.success is False
        assert result.error is not None
        assert "not yet implemented" in result.error.lower()

    @pytest.mark.asyncio
    async def test_execute_nonexistent_agent(self, agent_engine):
        """测试执行不存在的 Agent"""
        result = await agent_engine.execute_agent(
            "nonexistent_agent",
            "Hello"
        )

        assert result.success is False
        assert "not found" in result.error
