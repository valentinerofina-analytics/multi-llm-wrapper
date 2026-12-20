from unittest.mock import patch
import pytest
from multi_llm.gemini_client import GeminiClient
from multi_llm.base import LLMError


@patch("multi_llm.gemini_client.genai.Client")
def test_generate_success(mock_client):
    mock_client.return_value.models.generate_content.return_value.text = "Vanakkam"

    client = GeminiClient(api_key="fake")
    assert client.generate("hi", system="be nice") == "Vanakkam"


@patch("multi_llm.gemini_client.genai.Client")
def test_generate_wraps_errors(mock_client):
    mock_client.return_value.models.generate_content.side_effect = Exception("boom")

    client = GeminiClient(api_key="fake")
    with pytest.raises(LLMError):
        client.generate("hi")