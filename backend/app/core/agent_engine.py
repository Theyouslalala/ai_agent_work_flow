from typing import Optional, Dict, Any, List
from enum import Enum
from pydantic import BaseModel, Field
from app.core.llm_manager import llm_manager
from loguru import logger


class AgentType(str, Enum):
    """Agent 类型枚举"""
    LLM = "llm"
    TOOL = "tool"
    COMPOSITE = "composite"

class AgentConfig(BaseModel):
    """Agent 配置"""
    name: str
    type: AgentType
    model: Optional[str] = None
    system_prompt: Optional[str] = None
    tools: Optional[List[str]] = None
    sub_agents: Optional[List[str]] = None  # 子 Agent 名称列表
    max_iterations: int = Field(10, gt=0, le=100)
    temperature: float = Field(0.7, ge=0.0, le=2.0)


class AgentResult(BaseModel):
    """Agent 执行结果"""
    success: bool
    output: Any
    error: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None


class Agent:
    """Agent 基类"""

    def __init__(self, config: AgentConfig):
        self.config = config
        self.name = config.name
        self.type = config.type

    async def execute(self, input_data: Any, **kwargs) -> AgentResult:
        """
        执行 Agent

        Args:
            input_data: 输入数据
            **kwargs: 额外参数，如 provider

        Returns:
            AgentResult: 执行结果
        """
        raise NotImplementedError


class LLMAgent(Agent):
    """基于 LLM 的 Agent"""

    async def execute(self, input_data: Any, **kwargs) -> AgentResult:
        """执行 LLM Agent"""
        try:
            messages = []

            # 添加系统提示词
            if self.config.system_prompt:
                messages.append({
                    "role": "system",
                    "content": self.config.system_prompt,
                })

            # 添加用户输入
            if isinstance(input_data, str):
                messages.append({"role": "user", "content": input_data})
            elif isinstance(input_data, list):
                messages.extend(input_data)
            else:
                logger.warning(f"Unsupported input type: {type(input_data)}, converting to string")
                messages.append({"role": "user", "content": str(input_data)})

            # 调用 LLM
            provider = kwargs.get("provider", "openai")
            model = self.config.model or "gpt-4o"

            response = await llm_manager.chat(
                provider=provider,
                model=model,
                messages=messages,
                temperature=self.config.temperature,
            )

            return AgentResult(
                success=True,
                output=response["content"],
                metadata={"usage": response.get("usage")},
            )
        except Exception as e:
            logger.error(f"LLM Agent execution failed: {e}")
            return AgentResult(
                success=False,
                output=None,
                error=str(e),
            )

class ToolAgent(Agent):
    """工具调用 Agent"""

    async def execute(self, input_data: Any, **kwargs) -> AgentResult:
        """执行工具 Agent"""
        # TODO: 实现工具调用逻辑
        logger.warning(f"ToolAgent {self.name} execute called but not implemented")
        return AgentResult(
            success=False,
            output=None,
            error=f"ToolAgent {self.name} is not yet implemented",
        )


class CompositeAgent(Agent):
    """组合 Agent"""

    def __init__(self, config: AgentConfig, sub_agents: List[Agent]):
        super().__init__(config)
        self.sub_agents = sub_agents

    async def execute(self, input_data: Any, **kwargs) -> AgentResult:
        """执行组合 Agent"""
        if not self.sub_agents:
            logger.warning(f"CompositeAgent {self.name} has no sub-agents")
            return AgentResult(
                success=False,
                output=None,
                error=f"CompositeAgent {self.name} has no sub-agents configured",
            )

        try:
            results = []
            current_input = input_data

            for agent in self.sub_agents:
                result = await agent.execute(current_input, **kwargs)
                if not result.success:
                    return result
                results.append(result.output)
                current_input = result.output

            return AgentResult(
                success=True,
                output=current_input,
                metadata={"sub_results": results},
            )
        except Exception as e:
            logger.error(f"Composite Agent execution failed: {e}")
            return AgentResult(
                success=False,
                output=None,
                error=str(e),
            )

# Agent 注册表
_AGENT_REGISTRY: Dict[AgentType, type] = {
    AgentType.LLM: LLMAgent,
    AgentType.TOOL: ToolAgent,
    AgentType.COMPOSITE: CompositeAgent,
}


class AgentEngine:
    """Agent 引擎"""

    def __init__(self):
        self.agents: Dict[str, Agent] = {}

    def create_agent(self, config: AgentConfig) -> Agent:
        """创建 Agent"""
        agent_class = _AGENT_REGISTRY.get(config.type)
        if agent_class is None:
            raise ValueError(f"Unknown agent type: {config.type}")

        # 对于 CompositeAgent，解析子 Agent
        if config.type == AgentType.COMPOSITE:
            sub_agents = []
            if config.sub_agents:
                for sub_agent_name in config.sub_agents:
                    sub_agent = self.get_agent(sub_agent_name)
                    if sub_agent:
                        sub_agents.append(sub_agent)
                    else:
                        logger.warning(f"Sub-agent {sub_agent_name} not found")
            agent = CompositeAgent(config, sub_agents)
        else:
            agent = agent_class(config)

        self.agents[config.name] = agent
        return agent

    def get_agent(self, name: str) -> Optional[Agent]:
        """获取 Agent"""
        return self.agents.get(name)

    async def execute_agent(self, name: str, input_data: Any, **kwargs) -> AgentResult:
        """执行 Agent"""
        agent = self.get_agent(name)
        if agent is None:
            return AgentResult(
                success=False,
                output=None,
                error=f"Agent {name} not found",
            )
        return await agent.execute(input_data, **kwargs)

# 全局 Agent 引擎实例
agent_engine = AgentEngine()
