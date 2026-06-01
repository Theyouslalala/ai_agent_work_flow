import pytest
from unittest.mock import patch, AsyncMock
from app.core.llm_manager import LLMManager


class TestLLMManager:
    """LLMManager 测试类"""

    def test_initialize_providers(self):
        """测试初始化提供商（需要 API key）"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-openai-key"
            mock_settings.ANTHROPIC_API_KEY = "test-anthropic-key"
            mock_settings.OPENAI_MODELS = ["gpt-4", "gpt-3.5-turbo"]
            mock_settings.ANTHROPIC_MODELS = ["claude-3-opus", "claude-3-sonnet"]
            manager = LLMManager()

            assert "openai" in manager.providers
            assert "anthropic" in manager.providers

    def test_initialize_providers_no_keys(self):
        """测试没有 API 密钥时的初始化"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = None
            mock_settings.ANTHROPIC_API_KEY = None
            mock_settings.OPENAI_MODELS = ["gpt-4"]
            mock_settings.ANTHROPIC_MODELS = ["claude-3"]

            manager = LLMManager()
            assert len(manager.providers) == 0

    def test_get_available_providers(self):
        """测试获取可用提供商"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-key"
            mock_settings.ANTHROPIC_API_KEY = "test-key"
            mock_settings.OPENAI_MODELS = ["gpt-4"]
            mock_settings.ANTHROPIC_MODELS = ["claude-3"]
            manager = LLMManager()

            providers = manager.get_available_providers()
            assert "openai" in providers
            assert "anthropic" in providers

    def test_get_available_models(self):
        """测试获取可用模型"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-key"
            mock_settings.ANTHROPIC_API_KEY = "test-key"
            mock_settings.OPENAI_MODELS = ["gpt-4", "gpt-3.5-turbo"]
            mock_settings.ANTHROPIC_MODELS = ["claude-3-opus"]
            manager = LLMManager()

            openai_models = manager.get_available_models("openai")
            assert "gpt-4" in openai_models
            assert "gpt-3.5-turbo" in openai_models

            anthropic_models = manager.get_available_models("anthropic")
            assert "claude-3-opus" in anthropic_models

    def test_get_available_models_unknown_provider(self):
        """测试获取未知提供商的模型"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-key"
            mock_settings.ANTHROPIC_API_KEY = None
            mock_settings.OPENAI_MODELS = ["gpt-4"]
            mock_settings.ANTHROPIC_MODELS = []
            manager = LLMManager()

            models = manager.get_available_models("unknown")
            assert models == []

    def test_get_api_key(self):
        """测试获取 API 密钥"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-openai-key"
            mock_settings.ANTHROPIC_API_KEY = "test-anthropic-key"
            mock_settings.OPENAI_MODELS = ["gpt-4"]
            mock_settings.ANTHROPIC_MODELS = ["claude-3"]
            manager = LLMManager()

            openai_key = manager._get_api_key("openai")
            assert openai_key == "test-openai-key"

            anthropic_key = manager._get_api_key("anthropic")
            assert anthropic_key == "test-anthropic-key"

    def test_get_api_key_unknown_provider(self):
        """测试获取未知提供商的 API 密钥"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-key"
            mock_settings.ANTHROPIC_API_KEY = None
            mock_settings.OPENAI_MODELS = ["gpt-4"]
            mock_settings.ANTHROPIC_MODELS = []
            manager = LLMManager()

            key = manager._get_api_key("unknown")
            assert key is None

    @pytest.mark.asyncio
    async def test_chat_with_openai(self):
        """测试与 OpenAI 对话"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-openai-key"
            mock_settings.ANTHROPIC_API_KEY = None
            mock_settings.OPENAI_MODELS = ["gpt-4"]
            mock_settings.ANTHROPIC_MODELS = []
            manager = LLMManager()

            messages = [{"role": "user", "content": "Hello"}]

            result = await manager.chat(
                provider="openai",
                model="gpt-4",
                messages=messages,
                temperature=0.7,
            )

            assert "content" in result
            assert "model" in result
            assert "usage" in result
            assert result["model"] == "gpt-4"

    @pytest.mark.asyncio
    async def test_chat_with_anthropic(self):
        """测试与 Anthropic 对话"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = None
            mock_settings.ANTHROPIC_API_KEY = "test-anthropic-key"
            mock_settings.OPENAI_MODELS = []
            mock_settings.ANTHROPIC_MODELS = ["claude-3-opus"]
            manager = LLMManager()

            messages = [{"role": "user", "content": "Hello"}]

            result = await manager.chat(
                provider="anthropic",
                model="claude-3-opus",
                messages=messages,
                temperature=0.5,
            )

            assert "content" in result
            assert "model" in result

    @pytest.mark.asyncio
    async def test_chat_unknown_provider(self):
        """测试与未知提供商对话"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-key"
            mock_settings.ANTHROPIC_API_KEY = None
            mock_settings.OPENAI_MODELS = ["gpt-4"]
            mock_settings.ANTHROPIC_MODELS = []
            manager = LLMManager()

            messages = [{"role": "user", "content": "Hello"}]

            with pytest.raises(ValueError, match="not configured"):
                await manager.chat(
                    provider="unknown",
                    model="some-model",
                    messages=messages,
                )

    @pytest.mark.asyncio
    async def test_chat_no_api_key(self):
        """测试没有 API 密钥时对话"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = None
            mock_settings.ANTHROPIC_API_KEY = None
            mock_settings.OPENAI_MODELS = ["gpt-4"]
            mock_settings.ANTHROPIC_MODELS = []
            manager = LLMManager()
            # 手动添加 provider 但不设置密钥
            manager.providers["openai"] = {"models": ["gpt-4"]}

            messages = [{"role": "user", "content": "Hello"}]

            with pytest.raises(ValueError, match="API key not configured"):
                await manager.chat(
                    provider="openai",
                    model="gpt-4",
                    messages=messages,
                )

    @pytest.mark.asyncio
    async def test_chat_with_max_tokens(self):
        """测试带 max_tokens 参数的对话"""
        with patch('app.core.llm_manager.settings') as mock_settings:
            mock_settings.OPENAI_API_KEY = "test-openai-key"
            mock_settings.ANTHROPIC_API_KEY = None
            mock_settings.OPENAI_MODELS = ["gpt-4"]
            mock_settings.ANTHROPIC_MODELS = []
            manager = LLMManager()

            messages = [{"role": "user", "content": "Hello"}]

            result = await manager.chat(
                provider="openai",
                model="gpt-4",
                messages=messages,
                temperature=0.7,
                max_tokens=100,
            )

            assert "content" in result
