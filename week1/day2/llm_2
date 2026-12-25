
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

apikey = os.getenv("GROQ_API_KEY")

if not apikey:
    raise ValueError("API ERROR")

client = Groq(api_key=apikey)

model = "openai/gpt-oss-120b"
role = "user"
prompt = "What context do you have of this chat"

message = {
    "role": role,
    "content": prompt
}

messages = [message]

response = client.chat.completions.create(
    model=model,
    messages=messages
)

print(response.choices[0].message.content)
