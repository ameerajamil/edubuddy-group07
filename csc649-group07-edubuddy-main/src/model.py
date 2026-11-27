
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY is missing from .env")

client = OpenAI(api_key=api_key)

MODEL_NAME = "gpt-4.1-mini"


def generate_response(user_question, retrieved_data):
    from src.prompts import build_prompt

    prompt = build_prompt(user_question, retrieved_data)

    try:
        response = client.responses.create(
            model=MODEL_NAME,
            input=prompt
        )

        return response.output_text

    except Exception as error:
        print("OpenAI API Error:", error)
        return "Sorry, the chatbot is temporarily unavailable. Please try again later."
