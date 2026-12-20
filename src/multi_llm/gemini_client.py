import os
from google import genai
from google.genai import types
from .base import LLMClient, LLMError


class GeminiClient(LLMClient):
    def __init__(self, model: str = "gemini-3.5-flash-lite", api_key: str | None = None):
        super().__init__(model, api_key or os.getenv("GEMINI_API_KEY"))
        self._client = genai.Client(api_key=self.api_key)

    def generate(self, prompt: str, system: str | None = None) -> str:
        try:
            resp = self._client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=types.GenerateContentConfig(system_instruction=system),
            )
            return resp.text
        except Exception as e:
            raise LLMError(f"Gemini error: {e}") from e