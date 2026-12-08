import os
from groq import Groq

# Load env variables
from dotenv import load_dotenv
load_dotenv()

# Create an API Client
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
messages =[
    {
        "role":"user",
        "content":"What are the MCP tools of Huggingface?"
    }
]

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages,
    tools=[
        {
            "type": "mcp",
            "server_label": "Huggingface",
            "server_url": "https://huggingface.co/mcp",
        }
    ],
)

print(response)