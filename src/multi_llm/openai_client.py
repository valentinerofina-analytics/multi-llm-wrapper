import os
from openai import OpenAI
from .base import LLMClient, LLMError


class OpenAIClient(LLMClient):
    def __init__(self, model: str = "gpt-4o-mini", api_key: str | None = None):
        super().__init__(model, api_key or os.getenv("OPENAI_API_KEY"))
        self._client = OpenAI(api_key=self.api_key)

    def generate(self, prompt: str, system: str | None = None) -> str:
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})
        try:
            resp = self._client.chat.completions.create(
                model=self.model, messages=messages
            )
            return resp.choices[0].message.content
        except Exception as e:
            raise LLMError(f"OpenAI error: {e}") from e