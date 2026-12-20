import logging
import time

from .base import LLMClient, LLMError

logger = logging.getLogger(__name__)


class FallbackClient(LLMClient):
    """Tries each client in order, retrying with exponential backoff."""

    def __init__(self, clients: list[LLMClient], max_retries: int = 2, backoff: float = 1.0):
        if not clients:
            raise ValueError("FallbackClient needs at least one client")
        super().__init__(model="fallback-chain")
        self.clients = clients
        self.max_retries = max_retries
        self.backoff = backoff

    def generate(self, prompt: str, system: str | None = None) -> str:
        errors = []
        for client in self.clients:
            name = type(client).__name__
            for attempt in range(self.max_retries + 1):
                try:
                    return client.generate(prompt, system=system)
                except LLMError as e:
                    logger.warning("%s attempt %d failed: %s", name, attempt + 1, e)
                    errors.append(f"{name} (attempt {attempt + 1}): {e}")
                    if attempt < self.max_retries:
                        time.sleep(self.backoff * (2 ** attempt))
        raise LLMError("All providers failed:\n" + "\n".join(errors))