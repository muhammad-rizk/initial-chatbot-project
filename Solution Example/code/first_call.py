import importlib
import os

# we will be using the ollama package to talk to the open source model.
try:
    ollama = importlib.import_module("ollama")
except ImportError:
    print("Required package 'ollama' is not installed. Install it with `pip install ollama`.")
    raise

MODEL = os.environ.get("CHAT_MODEL", "llama3.2:3b")

try:
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "user", "content": "In one sentence, confirm you are working."}
        ],
        options={"temperature": 0.7},
    )
    print(response["message"]["content"])
except Exception as e:
    print(f"Something went wrong talking to Ollama: {e}")
    print("Is Ollama running? Try `ollama serve`, then `ollama pull llama3.2:3b`.") 