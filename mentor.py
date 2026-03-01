from google import genai
import json
import os

API_KEY = "AIzaSyCLay4MM6-46XVpZsjUgDQUz774sZ6abGU"

client = genai.Client(api_key=API_KEY)
MEMORY_FILE = "memory.json"


def load_memory():
    if os.path.exists(MEMORY_FILE):
        return json.load(open(MEMORY_FILE))
    return {"practice_topics": [], "study_sessions": 0}


def save_memory(data):
    json.dump(data, open(MEMORY_FILE, "w"), indent=2)


def ask_ai(question):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
You are an ECET mentor.

IMPORTANT:
Return ONLY clean HTML.
Use only these tags:
<h2>, <h3>, <p>, <ul>, <li>, <strong>, <pre>, <code>, <hr>

Explain clearly and professionally.

Question:
{question}
"""
    )
    return response.text


def generate_quiz(topic):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
Generate 5 ECET-level short practice questions on {topic}.

Return ONLY clean HTML using:
<h3>, <ul>, <li>, <strong>
"""
    )
    return response.text