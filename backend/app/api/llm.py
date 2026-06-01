from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.schemas.llm import (
    LLMConfigCreate,
    LLMConfigUpdate,
    LLMConfigResponse,
    LLMConfigList,
    LLMChatRequest,
    LLMChatResponse,
)
from app.services.llm_service import LLMService

router = APIRouter()


@router.get("/configs", response_model=LLMConfigList)
def list_llm_configs(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    """获取所有 LLM 配置"""
    service = LLMService(db)
    total = len(service.list_configs(skip=0, limit=10000))
    configs = service.list_configs(skip=skip, limit=limit)
    return LLMConfigList(total=total, items=configs)


@router.post("/configs", response_model=LLMConfigResponse)
def create_llm_config(config: LLMConfigCreate, db: Session = Depends(get_db)):
    """创建 LLM 配置"""
    service = LLMService(db)
    return service.create_config(config)


@router.get("/configs/{config_id}", response_model=LLMConfigResponse)
def get_llm_config(config_id: int, db: Session = Depends(get_db)):
    """获取单个 LLM 配置"""
    service = LLMService(db)
    config = service.get_config(config_id)
    if config is None:
        raise HTTPException(status_code=404, detail="LLM config not found")
    return config


@router.put("/configs/{config_id}", response_model=LLMConfigResponse)
def update_llm_config(
    config_id: int,
    config: LLMConfigUpdate,
    db: Session = Depends(get_db),
):
    """更新 LLM 配置"""
    service = LLMService(db)
    result = service.update_config(config_id, config)
    if result is None:
        raise HTTPException(status_code=404, detail="LLM config not found")
    return result


@router.delete("/configs/{config_id}")
def delete_llm_config(config_id: int, db: Session = Depends(get_db)):
    """删除 LLM 配置"""
    service = LLMService(db)
    if not service.delete_config(config_id):
        raise HTTPException(status_code=404, detail="LLM config not found")
    return {"message": "LLM config deleted successfully"}


@router.post("/chat", response_model=LLMChatResponse)
async def chat_with_llm(request: LLMChatRequest, db: Session = Depends(get_db)):
    """与 LLM 对话"""
    service = LLMService(db)
    result = await service.chat(request)
    return LLMChatResponse(
        content=result.get("content", ""),
        model=result.get("model", request.model),
    )
