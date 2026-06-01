from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime


class HistoryResponse(BaseModel):
    id: int
    workflow_id: Optional[int]
    status: str
    input_data: Optional[Dict[str, Any]]
    output_data: Optional[Dict[str, Any]]
    error_message: Optional[str]
    started_at: datetime
    completed_at: Optional[datetime]

    class Config:
        from_attributes = True


class HistoryList(BaseModel):
    total: int
    items: List[HistoryResponse]
