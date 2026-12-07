import os
import sys
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError

load_dotenv()

MODEL_ID = "gemini-3.5-flash-lite"
SYSTEM_PROMPT = "You are a concise, direct technical assistant."
LIVE_LOG_FILE = Path("live_chat_log.txt")
TRANSCRIPT_FILE = Path("session_transcript.txt")


def create_chat_session() -> tuple[genai.Client, genai.chats.Chat]:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not found in .env file.")
        sys.exit(1)

    client = genai.Client(api_key=api_key)
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature=0.7,
    )
    chat = client.chats.create(model=MODEL_ID, config=config)
    return client, chat


def append_turn_to_log(user_text: str, ai_text: str) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}]\nYou: {user_text}\nAI: {ai_text}\n{'-' * 40}\n"
    with LIVE_LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(entry)


def save_full_history(chat: genai.chats.Chat) -> None:
    lines: list[str] = []
    for message in chat.get_history():
        role = "You" if message.role == "user" else "AI"
        text = message.parts[0].text if message.parts else ""
        lines.append(f"{role}: {text}")

    TRANSCRIPT_FILE.write_text("\n\n".join(lines), encoding="utf-8")
    print(f"Full session saved to {TRANSCRIPT_FILE}")


def main() -> None:
    client, chat = create_chat_session()
    print(f"Connected to {MODEL_ID}. Type 'exit' or 'quit' to stop.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting.")
            break

        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        print("AI: ", end="", flush=True)
        full_reply: list[str] = []
        try:
            response_stream = chat.send_message_stream(user_input)
            for chunk in response_stream:
                if chunk.text:
                    print(chunk.text, end="", flush=True)
                    full_reply.append(chunk.text)
            print("\n")
            append_turn_to_log(user_input, "".join(full_reply))
        except APIError as e:
            print(f"\n[API Error]: {e.message}\n")
        except Exception as e:
            print(f"\n[Unexpected Error]: {e}\n")

    save_full_history(chat)
    client.close()


if __name__ == "__main__":
    main()