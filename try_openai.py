import sys
sys.path.insert(0, "src")

from dotenv import load_dotenv
load_dotenv()

from multi_llm.openai_client import OpenAIClient

client = OpenAIClient()
print(client.generate("Say hi in Tamil"))