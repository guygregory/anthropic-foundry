from anthropic import AnthropicFoundry
from dotenv import load_dotenv
import os

load_dotenv()
endpoint = os.getenv("ANTHROPIC_FOUNDRY_ENDPOINT")
deployment_name = os.getenv("ANTHROPIC_CHAT_MODEL_ID")
api_key = os.getenv("ANTHROPIC_API_KEY")

client = AnthropicFoundry(
    api_key=api_key,
    base_url=endpoint
)

message = client.messages.create(
    model=deployment_name,
    messages=[
        {"role": "user", "content": "What is the capital of France?"}
    ],
    max_tokens=1024,
)

print(message.content[0].text)