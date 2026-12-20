from unittest.mock import patch, MagicMock
import pytest
from multi_llm.openai_client import OpenAIClient
from multi_llm.base import LLMError


@patch("multi_llm.openai_client.OpenAI")
def test_generate_success(mock_openai):
    resp = MagicMock()
    resp.choices[0].message.content = "Vanakkam"
    mock_openai.return_value.chat.completions.create.return_value = resp

    client = OpenAIClient(api_key="fake")
    assert client.generate("hi", system="be nice") == "Vanakkam"


@patch("multi_llm.openai_client.OpenAI")
def test_generate_wraps_errors(mock_openai):
    mock_openai.return_value.chat.completions.create.side_effect = Exception("boom")

    client = OpenAIClient(api_key="fake")
    with pytest.raises(LLMError):
        client.generate("hi")