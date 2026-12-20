from unittest.mock import patch, MagicMock
import pytest
from multi_llm.claude_client import ClaudeClient
from multi_llm.base import LLMError


@patch("multi_llm.claude_client.anthropic.Anthropic")
def test_generate_success(mock_anthropic):
    resp = MagicMock()
    resp.content[0].text = "Vanakkam"
    mock_anthropic.return_value.messages.create.return_value = resp

    client = ClaudeClient(api_key="fake")
    assert client.generate("hi", system="be nice") == "Vanakkam"


@patch("multi_llm.claude_client.anthropic.Anthropic")
def test_generate_wraps_errors(mock_anthropic):
    mock_anthropic.return_value.messages.create.side_effect = Exception("boom")

    client = ClaudeClient(api_key="fake")
    with pytest.raises(LLMError):
        client.generate("hi")