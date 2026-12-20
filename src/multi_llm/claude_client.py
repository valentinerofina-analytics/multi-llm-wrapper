import os
import anthropic
from .base import LLMClient, LLMError


class ClaudeClient(LLMClient):
    def __init__(self, model: str = "claude-haiku-5-5", api_key: str | None = None):
        super().__init__(model, api_key or os.getenv("ANTHROPIC_API_KEY"))
        self._client = anthropic.Anthropic(api_key=self.api_key)

    def generate(self, prompt: str, system: str | None = None) -> str:
        kwargs = {
            "model": self.model,
            "max_tokens": 1024,
            "messages": [{"role": "user", "content": prompt}],
        }
        if system:
            kwargs["system"] = system
        try:
            resp = self._client.messages.create(**kwargs)
            return resp.content[0].text
        except Exception as e:
            raise LLMError(f"Claude error: {e}") from e