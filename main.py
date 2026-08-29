
# Before running: activate the virtual environment using:
# Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
# .venv\Scripts\Activate.ps1


import os
import requests
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

url = "https://api.groq.com/openai/v1/responses"

headers = {
    "Authorization": f"Bearer {api_key}"
}

system_prompt = "You are a helpful assistant. Answer clearly and simply."

conversation_history = [
    {
        "role": "system",
        "content": system_prompt
    }
]

while True:

    user_input = input("You: ")


    if user_input.lower().strip() in ["exit","quit"]:
        print("Goodbye!")
        break

    if not user_input.strip():
        print("Please enter a message.\n")
        continue


    conversation_history.append({
        "role": "user",
        "content": user_input
    })


    data = {
    "model": "openai/gpt-oss-20b",
    "input": conversation_history
    }

    response = requests.post(
    url,
    headers=headers,
    json=data
    )

    # print(f"####  {response.status_code}  ####")

    result = response.json()
    ai_response = result["output"][1]["content"][0]["text"]

    conversation_history.append({
        "role": "assistant",
        "content": ai_response
    })

    print(f"Ai : {ai_response}\n")



    