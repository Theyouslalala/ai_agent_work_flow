from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Dict, Any, List
from datetime import datetime


class LLMConfigCreate(BaseModel):
    provider: str = Field(..., pattern="^(openai|anthropic|local)$")
    model: str = Field(..., min_length=1, max_length=100)
    api_key: Optional[str] = None
    config: Optional[Dict[str, Any]] = None


class LLMConfigUpdate(BaseModel):
    provider: Optional[str] = Field(None, pattern="^(openai|anthropic|local)$")
    model: Optional[str] = Field(None, min_length=1, max_length=100)
    api_key: Optional[str] = None
    config: Optional[Dict[str, Any]] = None


class LLMConfigResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    provider: str
    model: str
    config: Optional[Dict[str, Any]] = None
    created_at: datetime


class LLMConfigList(BaseModel):
    total: int
    items: List[LLMConfigResponse]


class LLMChatRequest(BaseModel):
    model: str
    messages: List[Dict[str, str]]
    temperature: float = Field(0.7, ge=0.0, le=2.0)
    max_tokens: Optional[int] = None

class LLMChatResponse(BaseModel):
    content: str
    model: str
    usage: Optional[Dict[str, int]] = None
