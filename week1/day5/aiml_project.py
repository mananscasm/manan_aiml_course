
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
from pypdf import PdfReader
from docx import Document
import json

file_path = Path(r"C:\Users\manan\manan_aiml_course\week1\day5\ResumeMM.pdf")

if not file_path.exists():
    raise FileNotFoundError(f"Resume not found: {file_path}")


def extract_text(file_path):
    if file_path.suffix.lower() == ".pdf":
        reader = PdfReader(file_path)
        text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    elif file_path.suffix.lower() == ".docx":
        doc = Document(file_path)
        text = "\n".join(
            para.text for para in doc.paragraphs
        )

    else:
        raise ValueError("Unsupported file format")

    return text


text = extract_text(file_path)

load_dotenv()

apikey = os.getenv("GROQ_API_KEY")

if not apikey:
    raise ValueError("API ERROR")


class Ticket(BaseModel):
    name: str
    skills: list[str]
    Yoe: float
    projects: list[str]
    matching_percentage: float
    phone_no: str
    email: str


client = Groq(api_key=apikey)

schema = Ticket.model_json_schema()

response_format = {
    "type": "json_object"
}

model = "openai/gpt-oss-120b"

hr = """
Skills: At least one of C++, Python, Java if not then whole matching score is 0.
Experience: strictly less than 2 years if not then whole matching score is 0.
Projects: More than one valid technical project if not then whole matching score 0.
"""

prompt = f"""
Analyse the following resume.

Resume:
{text}

HR Requirements:
{hr}

Return information strictly according to this schema:
{schema}

Calculate matching_percentage based on:
1. Skills: 40%
2. Experience: 30%
3. Technical projects: 30%

If a requirement is not satisfied, reduce the score accordingly.
Do not invent missing information.
Return only valid JSON.
"""

message_system = {
    "role": "system",
    "content": "You are a resume analyser AI assistant. Return responses in JSON."
}

message = {
    "role": "user",
    "content": prompt
}

messages = [message_system, message]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format=response_format
)

answer = response.choices[0].message.content

print(answer)

raw_json = answer
data_file = json.loads(raw_json)

ticket = Ticket(**data_file)

print("Matching Percentage:", ticket.matching_percentage)
eligible=False
message2 = {
        "role": "user",
        "content": f"""
        Draft a professional cover letter for this candidate.

        Resume:
        {text}

        HR Requirements:
        {hr}

        Use the candidate's actual skills and projects.
        Do not invent qualifications or experience.
        """
    }

response2 = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are a professional cover letter writer."
            },
            message2
        ]
    )
print(response2.choices[0].message.content)