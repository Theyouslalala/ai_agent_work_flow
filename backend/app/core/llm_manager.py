from typing import Optional, Dict, Any, List, TypedDict
from app.config import settings
from loguru import logger

class ProviderConfig(TypedDict):
    """LLM 提供商配置"""
    models: List[str]

class LLMManager:
    """LLM 管理器，负责管理多个 LLM 提供商"""

    def __init__(self):
        self.providers: Dict[str, ProviderConfig] = {}
        self._initialize_providers()

    def _initialize_providers(self):
        """初始化 LLM 提供商"""
        if settings.OPENAI_API_KEY:
            self.providers["openai"] = {
                "models": ["gpt-4o", "gpt-4", "gpt-3.5-turbo"],
            }
            logger.info("OpenAI provider initialized")

        if settings.ANTHROPIC_API_KEY:
            self.providers["anthropic"] = {
                "models": ["claude-sonnet-4-20250514", "claude-3-opus-20240229"],
            }
            logger.info("Anthropic provider initialized")

    async def chat(
        self,
        provider: str,
        model: str,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs,
    ) -> Dict[str, Any]:
        """
        与 LLM 对话

        Args:
            provider: LLM 提供商名称 (openai, anthropic)
            model: 模型名称
            messages: 消息列表，格式为 [{"role": "user", "content": "..."}]
            temperature: 温度参数，控制随机性 (0.0-2.0)
            max_tokens: 最大生成 token 数
            **kwargs: 其他参数

        Returns:
            包含 content, model, usage 的字典
        """
        if provider not in self.providers:
            raise ValueError(f"Provider {provider} not configured")

        available_models = self.providers[provider]["models"]
        if model not in available_models:
            logger.warning(f"Model {model} not in available models for {provider}, proceeding anyway")

        # 获取 API Key（不存储在实例中）
        api_key = self._get_api_key(provider)
        if not api_key:
            raise ValueError(f"API key not configured for provider {provider}")

        # TODO: 实现实际的 LLM 调用
        # 目前返回模拟响应
        return {
            "content": f"Mock response from {provider}/{model}",
            "model": model,
            "usage": {
                "prompt_tokens": 10,
                "completion_tokens": 20,
                "total_tokens": 30,
            },
        }

    def _get_api_key(self, provider: str) -> Optional[str]:
        """从配置获取 API Key（不存储在实例中）"""
        if provider == "openai":
            return settings.OPENAI_API_KEY
        elif provider == "anthropic":
            return settings.ANTHROPIC_API_KEY
        return None

    def get_available_providers(self) -> List[str]:
        """获取可用的 LLM 提供商"""
        return list(self.providers.keys())

    def get_available_models(self, provider: str) -> List[str]:
        """获取指定提供商的可用模型"""
        if provider not in self.providers:
            return []
        return self.providers[provider]["models"]

# 全局 LLM 管理器实例
llm_manager = LLMManager()
