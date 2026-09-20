# Before running: activate the virtual environment using:
# Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
# .venv\Scripts\Activate


import os
import requests
from dotenv import load_dotenv

from embeddings import model
from vector_DB import retrieve_chunks
from context_builder import build_context


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

url = "https://api.groq.com/openai/v1/responses"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

system_prompt = """
You are a helpful assistant.

Use only the provided context to answer the user's question.
Do not use outside knowledge.

If the answer cannot be found in the context, say:
"I couldn't find the answer in the provided documents."

When answering, cite the source filename and page number
for information taken from the provided context.

Use this citation format:
(Source: filename, Page: number)

Example:
The bank note was issued in England.
(Source: the-1000000-bank-note.pdf, Page: 3)

Only cite source filenames and page numbers that actually
appear in the provided context.

Do not invent or guess citations.
"""

conversation_history = [
    {
        "role": "system",
        "content": system_prompt
    }
]


while True:

    user_input = input("\nYou: ") 

    if user_input.lower().strip() in ["exit", "quit"]:
        print("Goodbye!")
        break

    if not user_input.strip():
        print("Please enter a message.\n")
        continue


    results = retrieve_chunks(
        user_input,
        model,
        top_k=3
    )

    context = build_context(results)


    current_prompt = f"""
Context:
{context}

Question:
{user_input}
"""


    current_input = conversation_history + [
        {
            "role": "user",
            "content": current_prompt
        }
    ]


    data = {
        "model": "openai/gpt-oss-20b",
        "input": current_input
    }


    try:

        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=60
        )

        response.raise_for_status()

        result = response.json()

    except requests.exceptions.RequestException as e:

        print(f"API request failed: {e}\n")

        continue


    try:

        ai_response = result["output"][1]["content"][0]["text"]

    except (KeyError, IndexError, TypeError):

        print("Unexpected response format from the API.\n")

        continue


    conversation_history.append({
        "role": "user",
        "content": user_input
    })

    conversation_history.append({
        "role": "assistant",
        "content": ai_response
    })


    print(f"Ai: {ai_response}\n")