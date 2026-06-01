from typing import Optional, List, Any
from sqlalchemy.orm import Session
from app.models.agent import Agent
from app.schemas.agent import AgentCreate, AgentUpdate
from app.core.agent_engine import agent_engine, AgentConfig, AgentType
from loguru import logger


class AgentService:
    def __init__(self, db: Session):
        self.db = db

    def list_agents(self, skip: int = 0, limit: int = 100) -> List[Agent]:
        return self.db.query(Agent).offset(skip).limit(limit).all()

    def get_agent(self, agent_id: int) -> Optional[Agent]:
        return self.db.query(Agent).filter(Agent.id == agent_id).first()

    def create_agent(self, agent: AgentCreate) -> Agent:
        config_dict = None
        if agent.config is not None:
            config_dict = agent.config.model_dump()

        db_agent = Agent(
            name=agent.name,
            type=agent.type,
            config=config_dict,
        )
        try:
            self.db.add(db_agent)
            self.db.commit()
            self.db.refresh(db_agent)
        except Exception:
            self.db.rollback()
            raise
        return db_agent

    def update_agent(self, agent_id: int, agent: AgentUpdate) -> Optional[Agent]:
        db_agent = self.get_agent(agent_id)
        if db_agent is None:
            return None

        update_data = agent.model_dump(exclude_unset=True)

        if "config" in update_data and update_data["config"] is not None:
            if hasattr(update_data["config"], "model_dump"):
                update_data["config"] = update_data["config"].model_dump()

        for key, value in update_data.items():
            setattr(db_agent, key, value)

        try:
            self.db.commit()
            self.db.refresh(db_agent)
        except Exception:
            self.db.rollback()
            raise
        return db_agent

    def delete_agent(self, agent_id: int) -> bool:
        db_agent = self.get_agent(agent_id)
        if db_agent is None:
            return False
        try:
            self.db.delete(db_agent)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
        return True

    async def execute_agent(self, agent_id: int, input_data: Any) -> Any:
        db_agent = self.get_agent(agent_id)
        if db_agent is None:
            raise ValueError(f"Agent {agent_id} not found")

        config_data = db_agent.config or {}
        try:
            agent_type = AgentType(db_agent.type)
        except ValueError:
            raise ValueError(f"Unknown agent type: {db_agent.type}")

        agent_config = AgentConfig(
            name=db_agent.name,
            type=agent_type,
            model=config_data.get("model"),
            system_prompt=config_data.get("system_prompt"),
            tools=config_data.get("tools"),
            sub_agents=config_data.get("sub_agents"),
            max_iterations=config_data.get("max_iterations", 10),
            temperature=config_data.get("temperature", 0.7),
        )

        agent = agent_engine.create_agent(agent_config)
        result = await agent.execute(input_data)
        return result
