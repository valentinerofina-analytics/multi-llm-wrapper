from dotenv import load_dotenv
load_dotenv()

from multi_llm.factory import get_client

client = get_client("gemini")
print(client.generate("Say hi in Tamil"))