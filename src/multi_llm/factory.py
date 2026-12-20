from .base import LLMClient
from .openai_client import OpenAIClient
from .claude_client import ClaudeClient
from .gemini_client import GeminiClient
from .resilient import FallbackClient

PROVIDERS = {
    "openai": OpenAIClient,
    "claude": ClaudeClient,
    "gemini": GeminiClient,
}


def get_client(provider: str, **kwargs) -> LLMClient:
    try:
        return PROVIDERS[provider.lower()](**kwargs)
    except KeyError:
        raise ValueError(
            f"Unknown provider '{provider}'. Choose from: {list(PROVIDERS)}"
        )


def get_fallback_client(providers: list[str], **kwargs) -> FallbackClient:
    return FallbackClient([get_client(p) for p in providers], **kwargs)