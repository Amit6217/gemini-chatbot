# main.py
"""
Simple terminal chatbot using Gemini API.
Requirements:
  pip install google-genai

Usage:
  python main.py
"""

import os
from dotenv import load_dotenv
from google import genai
import textwrap

load_dotenv()  # Load environment variables from .env file

API_KEY = os.getenv("GEMINI_API_KEY")

def build_prompt(system_prompt, history, max_chars=20000):
    parts = [f"System: {system_prompt}\n"]
    for turn in history:
        parts.append(f"{turn['role'].capitalize()}: {turn['content'].strip()}\n")
    prompt = "\n".join(parts)
    return prompt[-max_chars:]


def main():
    client = genai.Client(api_key=API_KEY)
    model = "gemini-2.0-flash-exp"  # You can change to gemini-1.5-pro, etc.

    system_prompt = (
        "You are a smart, concise assistant who chats in the terminal. "
        "Be helpful, explain clearly, and avoid unsafe actions."
    )

    history = []
    print("💬 Gemini Terminal Chat — type 'exit' to quit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye.")
            break

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye.")
            break
        if not user_input:
            continue

        history.append({"role": "user", "content": user_input})
        prompt_text = build_prompt(system_prompt, history[-10:])

        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt_text
            )
            bot_reply = response.text.strip()
        except Exception as e:
            bot_reply = f"[Error] {e}"

        print("\nBot:", textwrap.fill(bot_reply, width=90), "\n")
        history.append({"role": "assistant", "content": bot_reply})


if __name__ == "__main__":
    main()
