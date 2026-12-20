from abc import ABC, abstractmethod


class LLMError(Exception):
    """Any provider error ippadi wrap aagum."""


class LLMClient(ABC):
    def __init__(self, model: str, api_key: str | None = None):
        self.model = model
        self.api_key = api_key

    @abstractmethod
    def generate(self, prompt: str, system: str | None = None) -> str:
        """Prompt anuppi, text response return pannum."""