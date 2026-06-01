from typing import Optional, List, Any, Dict
from sqlalchemy.orm import Session
from app.models.llm import LLMConfig
from app.schemas.llm import LLMConfigCreate, LLMConfigUpdate, LLMChatRequest
from app.core.llm_manager import llm_manager


class LLMService:
    def __init__(self, db: Session):
        self.db = db

    def list_configs(self, skip: int = 0, limit: int = 100) -> List[LLMConfig]:
        return self.db.query(LLMConfig).offset(skip).limit(limit).all()

    def get_config(self, config_id: int) -> Optional[LLMConfig]:
        return self.db.query(LLMConfig).filter(LLMConfig.id == config_id).first()

    def create_config(self, config: LLMConfigCreate) -> LLMConfig:
        db_config = LLMConfig(
            provider=config.provider,
            model=config.model,
            api_key=config.api_key,
            config=config.config,
        )
        try:
            self.db.add(db_config)
            self.db.commit()
            self.db.refresh(db_config)
        except Exception:
            self.db.rollback()
            raise
        return db_config

    def update_config(self, config_id: int, config: LLMConfigUpdate) -> Optional[LLMConfig]:
        db_config = self.get_config(config_id)
        if db_config is None:
            return None

        update_data = config.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_config, key, value)

        try:
            self.db.commit()
            self.db.refresh(db_config)
        except Exception:
            self.db.rollback()
            raise
        return db_config

    def delete_config(self, config_id: int) -> bool:
        db_config = self.get_config(config_id)
        if db_config is None:
            return False
        try:
            self.db.delete(db_config)
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
        return True

    async def chat(self, request: LLMChatRequest) -> Dict[str, Any]:
        db_config = (
            self.db.query(LLMConfig)
            .filter(LLMConfig.model == request.model)
            .first()
        )

        provider = db_config.provider if db_config else "openai"

        result = await llm_manager.chat(
            provider=provider,
            model=request.model,
            messages=request.messages,
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )
        return result
