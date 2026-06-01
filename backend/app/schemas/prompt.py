from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from datetime import datetime


class PromptCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    template: str
    variables: Optional[List[str]] = None
    category: Optional[str] = None


class PromptUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    template: Optional[str] = None
    variables: Optional[List[str]] = None
    category: Optional[str] = None


class PromptResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: Optional[str] = None
    template: str
    variables: Optional[List[str]] = None
    category: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None


class PromptList(BaseModel):
    total: int
    items: List[PromptResponse]
