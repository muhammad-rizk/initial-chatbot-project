print("Initializing ...")

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
)

print("--- Chat Setup ---\n")
# 1. Ask for the System Prompt
sys_input = input("Set \033[32mSystem Prompt\033[0m [Press Enter for default 'helpful assistant']: ")
system_prompt = sys_input.strip() if sys_input.strip() else "You are a helpful assistant."

# 2. Ask for Temperature
temp_input = input("Set \033[32mTemperature\033[0m (0.0 - 2.0) [Press Enter for default 1.0]: ")
temperature = float(temp_input) if temp_input.strip() else 1.0

# 3. Ask for Top-P
topp_input = input("Set \033[32mTop-P\033[0m (0.0 - 1.0) [Press Enter for default 1.0]: ")
top_p = float(topp_input) if topp_input.strip() else 1.0

# Initialize conversation history with the system prompt
conversation_history = [{"role": "system", "content": system_prompt}]

print(f"\n--- Session configured with: Temp={temperature}, Top-P={top_p} ---")
print("Chat started! Type 'exit' to quit.\n")

while True:
    try:

        user_input = input("You: ")
        if user_input.strip().lower() in ["exit", "quit"]:
            print("Goodbye!")
            break
        
        if not user_input.strip():
            continue

    except KeyboardInterrupt:
        print("\nKeyboard Interrupt detected. Goodbye!")
        break

    # Add the user's new message straight into the ongoing history
    conversation_history.append({"role": "user", "content": user_input})
    
    # Send the whole list using the permanent configuration variables
    chat_completion = client.chat.completions.create(
        messages=conversation_history,
        model="llama-3.3-70b-versatile",
        temperature=temperature,
        top_p=top_p
    )
    
    assistant_response = chat_completion.choices[0].message.content
    print(f"\nAI: {assistant_response}\n")
    
    # Add the AI's response to keep the memory chain rolling
    conversation_history.append({"role": "assistant", "content": assistant_response})