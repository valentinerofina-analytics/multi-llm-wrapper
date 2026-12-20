import pytest
from multi_llm.base import LLMClient, LLMError
from multi_llm.resilient import FallbackClient


class FakeClient(LLMClient):
    def __init__(self, results):
        super().__init__("fake")
        self.results = list(results)
        self.calls = 0

    def generate(self, prompt, system=None):
        self.calls += 1
        result = self.results.pop(0)
        if isinstance(result, Exception):
            raise result
        return result


def test_retry_then_success():
    client = FakeClient([LLMError("temp"), "ok"])
    fb = FallbackClient([client], max_retries=2, backoff=0)
    assert fb.generate("hi") == "ok"
    assert client.calls == 2


def test_falls_back_to_next_provider():
    bad = FakeClient([LLMError("down")] * 3)
    good = FakeClient(["ok"])
    fb = FallbackClient([bad, good], max_retries=2, backoff=0)
    assert fb.generate("hi") == "ok"
    assert bad.calls == 3
    assert good.calls == 1


def test_all_providers_fail():
    a = FakeClient([LLMError("a")] * 3)
    b = FakeClient([LLMError("b")] * 3)
    fb = FallbackClient([a, b], max_retries=2, backoff=0)
    with pytest.raises(LLMError):
        fb.generate("hi")


def test_empty_client_list():
    with pytest.raises(ValueError):
        FallbackClient([])