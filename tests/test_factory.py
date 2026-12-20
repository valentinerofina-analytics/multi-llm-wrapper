import pytest
from multi_llm.factory import get_client
from multi_llm.openai_client import OpenAIClient
from multi_llm.claude_client import ClaudeClient
from multi_llm.gemini_client import GeminiClient


@pytest.mark.parametrize(
    "name, cls",
    [("openai", OpenAIClient), ("claude", ClaudeClient), ("gemini", GeminiClient)],
)
def test_get_client(name, cls):
    assert isinstance(get_client(name, api_key="fake"), cls)


def test_unknown_provider():
    with pytest.raises(ValueError):
        get_client("foo")