#  Navee AI Telegram Assistant

My First AI integrated project.

Telegram username : @tele_ai_reply_bot

An AI-powered Telegram chatbot built with Python,Groq AI (Llama 3.3),and SQLite.

Nova is capable of remembering conversations, storing long-term user information, and responding intelligently using a Large Language Model.

---

##  Features

-  AI-powered conversations using Groq (Llama 3.3)
-  Multi-turn conversation memory
-  Long-term user memory
-  SQLite database for chat history
-  Conversation history
-  Clear conversation command
-  Modular project architecture
-  Secure API key management using `.env`

---

##  Tech Stack

- Python 3
- python-telegram-bot
- Groq API
- Llama 3.3 70B
- SQLite
- Git
- VS Code

---

##  Project Structure

```
Telegram-AI-Bot/
│
├── bot.py                 # Telegram Bot
├── ai.py                  # AI communication
├── database.py            # SQLite database
├── memory.py              # Memory management
├── memory_extractor.py    # Long-term memory extraction
├── prompt_builder.py      # Prompt creation
├── prompts.py             # AI system prompts
├── config.py              # Configuration
├── chatbot.db             # SQLite Database
├── .env                   # API Keys (ignored)
├── .gitignore
└── README.md
```

---

##  Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/telegram-ai-assistant.git
```

Go inside the project

```bash
cd telegram-ai-assistant
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

##  Environment Variables

Create a `.env` file.

```env
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN

GROQ_API_KEY=YOUR_GROQ_API_KEY
```

---

##  Run the Bot

```bash
python bot.py
```

---

##  Available Commands

| Command | Description |
|----------|-------------|
| `/start` | Start the bot |
| `/help` | Show available commands |
| `/history` | Show recent conversation |
| `/clear` | Clear chat history |
| `/about` | About the bot |

---

##  Memory System

Nova maintains two types of memory:

### Short-Term Memory

- Remembers recent conversations
- Used for contextual responses

### Long-Term Memory

- Stores important user information
- Name
- Course
- Preferences
- Other useful facts

---

##  Demo

Example Conversation

```
User:
My name is Naveen.

Nova:
Nice to meet you, Naveen!

User:
What is my name?

Nova:
Your name is Naveen.
```

---

##  Future Improvements

-  Web Search
-  Voice Assistant
-  Image Understanding
-  PDF Chat
-  Calendar Integration
-  Email Assistant
-  Cloud Deployment
-  AI Tool Calling

---

##  Author

**Naveen Ch**

AI & ML Engineering Student

GitHub:
https://github.com/naveen153163

---

##  Support

If you like this project, consider giving it a ⭐ on GitHub!
