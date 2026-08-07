import importlib
import os
from dotenv import load_dotenv

try:
    ollama = importlib.import_module("ollama")
except ImportError:
    print("Required package 'ollama' is not installed. Install it with `pip install ollama`.")
    raise

load_dotenv()
MODEL = os.environ.get("CHAT_MODEL", "llama3.2:3b")
print(f"Using model: {MODEL}")
DEFAULT_SYSTEM_PROMPT = """You are a helpful assistant. If a request is ambiguous, ask a clarifying question instead of guessing."""

def load_system_prompt():
    """Configurable system prompt: load from a file if SYSTEM_PROMPT_FILE is set."""
    path = os.environ.get("SYSTEM_PROMPT_FILE")
    if path and os.path.exists(path):
        print(f"Loading system prompt from {path}")
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()
    return DEFAULT_SYSTEM_PROMPT

def main():
    messages = [{"role": "system", "content": load_system_prompt()}]

    print("Chatbot ready. Type 'exit' or 'quit' to leave.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        # Handle odd input
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not user_input: # empty input
            print("(Say something, or type 'exit' to leave.)\n")
            continue

        messages.append({"role": "user", "content": user_input})

        print("\nBot: ", end="", flush=True)
        reply = ""
        try:
            for chunk in ollama.chat(model=MODEL, messages=messages, stream=True, options={"temperature": 0.7}):
                piece = chunk["message"]["content"]
                print(piece, end="", flush=True)
                reply += piece
        except Exception as e:
            print(f"\n[Error talking to the model: {e}]\n")
            messages.pop()   # drop the turn we couldn't answer, keep history clean
            continue

        print("\n")  # newline after the bot's reply
        messages.append({"role": "assistant", "content": reply})
    
if __name__ == "__main__":
    main()