# Multi-LLM Wrapper

A small Python library that gives one common interface over the **OpenAI**, **Claude (Anthropic)** and **Gemini** APIs. Switch providers by changing one string, and keep your app running when a provider fails.

## Features
- Unified `generate(prompt, system=None)` method for all providers
- Factory function `get_client("openai" | "claude" | "gemini")`
- Automatic retries with exponential backoff
- Provider fallback chain (e.g. Gemini → Claude → OpenAI)
- Provider errors wrapped in a single `LLMError`
- PyTest suite with mocked API calls (no API keys needed to run tests)

## Setup

git clone https://github.com/valentinerofina-analytics/multi-llm-wrapper.git
cd multi-llm-wrapper
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt


Create a `.env` file in the project root:

OPENAI_API_KEY=your_key
ANTHROPIC_API_KEY=your_key
GEMINI_API_KEY=your_key

You only need keys for the providers you use.

## Usage

from dotenv import load_dotenv
from multi_llm.factory import get_client

load_dotenv()

client = get_client("claude")      # or "openai", "gemini"
print(client.generate("Explain RAG in one line", system="Be concise"))


### Retries and fallback

from dotenv import load_dotenv
from multi_llm.factory import get_fallback_client

load_dotenv()

client = get_fallback_client(["gemini", "claude", "openai"], max_retries=2, backoff=1.0)
print(client.generate("Explain RAG in one line"))

Each provider is retried up to `max_retries` times with exponential backoff (1s, 2s, 4s...). If it keeps failing, the next provider in the list is tried. If all providers fail, an `LLMError` is raised listing every failure.

### Error handling

from multi_llm.base import LLMError

try:
    client.generate("Hello")
except LLMError as e:
    print("LLM call failed:", e)


## Run tests

pytest -v

All 14 tests use mocked API calls, so no API keys or network are needed.

## Project structure

src/multi_llm/
  base.py            # LLMClient interface + LLMError
  openai_client.py   # OpenAI provider
  claude_client.py   # Anthropic Claude provider
  gemini_client.py   # Google Gemini provider
  resilient.py       # FallbackClient: retries + provider fallback
  factory.py         # get_client(), get_fallback_client()
tests/               # mocked unit tests

## Design notes
- Every provider implements the same `LLMClient` abstract class, so adding a new provider means one new file and one entry in the factory.
- API keys are read from environment variables and are never committed (`.env` is git-ignored).
- Provider-specific exceptions are converted to `LLMError`, so calling code handles one error type.

## Roadmap
- Streaming support
- Configurable logging
- Async clients
