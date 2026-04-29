import os

from fastapi import FastAPI
from openai import OpenAI
from mistralai import Mistral

from dotenv import dotenv_values


config = dotenv_values(".env")  # Returns a dict
# api_key = config["OPENAI_API_KEY"]

# print(api_key)

app = FastAPI()
# openai_client = OpenAI(api_key=api_key)
client = Mistral(api_key=config["MISTRAL_API_KEY"])


@app.get("/")
def root_controller():
    return {"status": "healthy"}


@app.get("/chat")
def chat_controller(prompt: str = "Inspire me"):
    response = client.chat.complete(
        model="mistral-small-2603",
        messages=[
            {"role": "user", "content": prompt}
        ],
    )
    statement = response.choices[0].message.content.strip()
    return {"statement": statement}
