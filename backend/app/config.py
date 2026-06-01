from pydantic_settings import BaseSettings
from typing import Optional, List
import os


class Settings(BaseSettings):
    # 数据库配置
    DATABASE_URL: str = "sqlite:///./data/database.db"

    # API Keys
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None

    # LLM 模型配置
    OPENAI_MODELS: List[str] = ["gpt-4o", "gpt-4", "gpt-3.5-turbo"]
    ANTHROPIC_MODELS: List[str] = ["claude-sonnet-4-20250514", "claude-3-opus-20240229"]

    # 应用配置
    SECRET_KEY: str = ""  # 必须在 .env 中设置
    DEBUG: bool = False  # 默认关闭，开发环境通过 .env 开启

    # 服务器配置
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # CORS 配置
    CORS_ORIGINS: List[str] = ["http://localhost:5173", "http://localhost:3000"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
