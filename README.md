# Multi-LLM Wrapper

A small Python library that gives one common interface over the **OpenAI**, **Claude (Anthropic)** and **Gemini** APIs. Switch providers by changing one string.

## Features
- Unified `generate(prompt, system=None)` method for all providers
- Factory function `get_client("openai" | "claude" | "gemini")`
- Provider errors wrapped in a single `LLMError`
- PyTest suite with mocked API calls (no API keys needed to run tests)

## Setup
```bash
git clone <your-repo-url>
cd multi-llm-wrapper
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Create a `.env` file:
```
OPENAI_API_KEY=your_key
ANTHROPIC_API_KEY=your_key
GEMINI_API_KEY=your_key
```

## Usage
```python
from dotenv import load_dotenv
from multi_llm.factory import get_client

load_dotenv()

client = get_client("claude")      # or "openai", "gemini"
print(client.generate("Explain RAG in one line", system="Be concise"))
```

## Run tests
```bash
pytest -v
```

## Project structure
```
src/multi_llm/
  base.py            # LLMClient interface + LLMError
  openai_client.py
  claude_client.py
  gemini_client.py
  factory.py         # get_client()
tests/               # mocked unit tests
```

## Roadmap
- Retries with backoff
- Fallback between providers
- Streaming support
- Logging