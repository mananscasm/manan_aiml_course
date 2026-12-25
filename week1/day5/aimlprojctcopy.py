
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
pdf_path = Path(r"C:\Users\manan\manan_aiml_course\week1\day5\ResumeMM.pdf")
if not pdf_path.exists():
    raise FileNotFoundError(f"PDF not found: {pdf_path}")

from pypdf import PdfReader

reader = PdfReader(r"C:\Users\manan\manan_aiml_course\week1\day5\ResumeMM.pdf")

text = "\n".join(
    page.extract_text() or ""
    for page in reader.pages
)

text=text[:5000]

load_dotenv()

apikey = os.getenv("GROQ_API_KEY")

if not apikey:
    raise ValueError("API ERROR")
class Ticket(BaseModel):
    name:str
    skills:str
    Yoe:str
    projects:str
    matching_percentage:str
    
client = Groq(api_key=apikey)
schema=Ticket.model_json_schema()

response_format={
    "type":"json_object"
}

model = "openai/gpt-oss-120b"
role = "user"

hr="skills: c++,python,java atleast one ; experience valid above 1yoe; projects more than one valid"
prompt = f'''{text}this is a customer resume and find me the personal info from it acordingly in return strictly based on this schema{schema} and find matching percentage against hr requirements from{hr} '''


message_system = {
    "role": "system",
    "content": "you are a resume analyser ai assistant which can help at resume analysing give response in json"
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
print(ticket.matching_percentage)
p=ticket.matching_percentage
a=p[0]+p[1]
if int(a)>50:
    print("eligible")
