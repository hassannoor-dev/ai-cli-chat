# AI CLI Chat

A lightweight, streaming command-line AI assistant built in Python using the official **Google GenAI SDK** (`google-genai`). Supports multi-turn conversation memory, real-time token streaming, and automatic session logging.

## Features

- **Real-Time Streaming:** Prints model responses token-by-token as they are generated instead of waiting for the full response.
- **Multi-Turn Context:** Maintains conversation history across turns using `client.chats.create()`.
- **Dual Session Logging:**
  - `chat_log.txt`: Appends each timestamped `You` / `AI` exchange live after every turn.
  - `session_transcript.txt`: Exports a clean, formatted transcript of the full session from `chat.get_history()` on exit.
- **Defensive Error Handling:** Gracefully handles missing API keys, empty inputs, `APIError` exceptions, and keyboard interrupts (`Ctrl+C`).

## Project Structure

```text
ai-cli-chat/
├── chat.py                 # Main CLI application
├── requirements.txt        # Python dependencies
├── .env                    # Local API key (ignored by Git)
├── .gitignore              # Git ignore rules
└── README.md               # Project documentation
```

## Setup & Installation

### 1. Clone the repository
```bash
git clone [https://github.com/hassannoor-dev/ai-cli-chat.git](https://github.com/hassannoor-dev/ai-cli-chat.git)
cd ai-cli-chat
```

### 2. Create and activate a virtual environment
**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure your API key
Create a `.env` file in the root directory and add your [Google AI Studio](https://aistudio.google.com/) API key:
```env
GEMINI_API_KEY=your_api_key_here
```

## Usage

Run the chatbot:
```bash
python chat.py
```

- Type your prompt and press **Enter** to chat.
- Type `exit` or `quit` (or press `Ctrl+C`) to end the session and save `session_transcript.txt`.

## Configuration

You can customize the model behavior at the top of `chat.py`:

| Constant | Default | Description |
| :--- | :--- | :--- |
| `MODEL_ID` | `"gemini-3.5-flash-lite"` | Gemini model used for generation |
| `SYSTEM_PROMPT` | `"You are a concise, direct technical assistant."` | System instructions guiding AI tone and behavior |
| `LIVE_LOG_FILE` | `Path("chat_log.txt")` | Output path for live per-turn append logs |
| `TRANSCRIPT_FILE` | `Path("session_transcript.txt")` | Output path for full session history export |
