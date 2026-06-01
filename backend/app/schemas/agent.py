from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class AgentConfig(BaseModel):
    model: Optional[str] = None
    system_prompt: Optional[str] = None
    tools: Optional[List[str]] = None
    max_iterations: int = 10
    temperature: float = 0.7


class AgentCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    type: str = Field(..., pattern="^(llm|tool|composite)$")
    config: Optional[AgentConfig] = None


class AgentUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    type: Optional[str] = Field(None, pattern="^(llm|tool|composite)$")
    config: Optional[AgentConfig] = None


class AgentResponse(BaseModel):
    id: int
    name: str
    type: str
    config: Optional[Dict[str, Any]]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


class AgentList(BaseModel):
    total: int
    items: List[AgentResponse]
