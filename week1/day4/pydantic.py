
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

load_dotenv()

apikey = os.getenv("GROQ_API_KEY")

if not apikey:
    raise ValueError("API ERROR")
class Ticket(BaseModel):
    name:str
    address:str
    issue:str
    
client = Groq(api_key=apikey)
schema=Ticket.model_json_schema()

response_format={
    "type":"json_object"
}

model = "openai/gpt-oss-120b"
role = "user"
text="Hello my name is Manan I live in delhi my phone number is 7355737805 i have concern with working of the appliance my email is abc@gmail.com"
prompt = f'''{text}this is a customer ticket and find me the personal info from it acordingly in return strictly based on this schema{schema}'''


message_system = {
    "role": "system",
    "content": "you are a helpful ai assistant which can help at anything give response in json"
}
message = {
    "role": role,
    "content": prompt
}

messages = [message_system,message]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format=response_format
)

print(response.choices[0].message.content)
answer=response.choices[0].message.content

import json

raw_json=answer
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)
print(ticket.name)
