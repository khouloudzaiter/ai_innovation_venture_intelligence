from langchain_anthropic import ChatAnthropic
from langchain_core.language_models import BaseChatModel
from langchain_openai import ChatOpenAI

from app.config import get_settings


class LLMService:
    """Thin abstraction over supported chat models.

    Provider is selected via the ``LLM_PROVIDER`` setting and falls back to a
    deterministic ``mock`` mode so the whole stack runs without API keys.
    """

    def __init__(self) -> None:
        self.settings = get_settings()

    @property
    def provider(self) -> str:
        return self.settings.llm_provider.lower()

    def is_mock(self) -> bool:
        return self.provider == "mock"

    def build_model(self) -> BaseChatModel:
        if self.provider == "openai":
            if not self.settings.openai_api_key:
                raise ValueError("OPENAI_API_KEY is required for the 'openai' provider.")
            return ChatOpenAI(
                model=self.settings.openai_model,
                api_key=self.settings.openai_api_key,
            )
        if self.provider == "anthropic":
            if not self.settings.anthropic_api_key:
                raise ValueError("ANTHROPIC_API_KEY is required for the 'anthropic' provider.")
            return ChatAnthropic(
                model=self.settings.anthropic_model,
                api_key=self.settings.anthropic_api_key,
            )
        raise ValueError(
            f"Unknown LLM provider '{self.provider}'. Use one of: mock, openai, anthropic."
        )


def get_llm_service() -> LLMService:
    return LLMService()
