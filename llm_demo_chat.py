import os
import sys
from google import genai

MODEL_NAME = "gemini-2.5-flash"  # Fast and ideal for interactive chat

# 2. ANSI Escape Codes for text coloring in the CLI
YOU_COLOR = "\033[34m"
GEMINI_COLOR = "\033[32m"
RESET = "\033[0m"
BOLD = "\033[1m"


def start_chat():
    system_prompt = "You are a helpful AI assistant."

    # Ensure API key is set
    if not os.environ.get("GEMINI_API_KEY"):
        print(
            "Error: GEMINI_API_KEY environment variable not found.",
            file=sys.stderr,
        )
        print("Please set it before running the script.", file=sys.stderr)
        return

    # Initialize the client (automatically picks up GEMINI_API_KEY)
    client = genai.Client()

    print("\033[H\033[J")  # Clear screen
    print(f"{BOLD}=== Gemini CLI Chat Initialized ==={RESET}")
    print(f"Default System Prompt: \"{system_prompt}\"")
    print("Type 'exit' or 'quit' to end the conversation.\n\n")

    custom_prompt = input("Write your own system prompt or keep the default (press Enter): ")

    if custom_prompt:
        system_prompt = custom_prompt
        print(f"Using custom prompt: \"{system_prompt}\"\n")
    else:
        print(f"Using default prompt: \"{system_prompt}\"\n")

    try:
        # 3. Create the chat session with history and system instruction
        chat = client.chats.create(
            model=MODEL_NAME,
            config=genai.types.GenerateContentConfig(
                system_instruction=system_prompt
            ),
        )

        # 4. Main conversation loop
        while True:
            try:
                # Get user input
                user_input = input(f"{YOU_COLOR}{BOLD}You:{RESET} ")

                # Check for exit commands
                if user_input.strip().lower() in ["exit", "quit"]:
                    print("\nGoodbye!")
                    break

                # Skip empty lines
                if not user_input.strip():
                    continue

                # Visual indicator for thinking
                print(f"{GEMINI_COLOR}{BOLD}Gemini:{RESET} Thinking...", end="\r")

                # Send message to the ongoing session
                response = chat.send_message(user_input)

                # Clear the "Thinking..." line and print the response
                print(" " * 30, end="\r")  # Overwrite line with spaces
                print(f"{GEMINI_COLOR}{BOLD}Gemini:{RESET} {response.text}\n")

            except KeyboardInterrupt:
                # Handle Ctrl+C gracefully
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\nAn error occurred during chat: {e}\n")

    except Exception as e:
        print(f"Failed to start chat session: {e}")


if __name__ == "__main__":
    print("Initializing ...")
    start_chat()