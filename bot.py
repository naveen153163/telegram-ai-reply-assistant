from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from config import BOT_TOKEN
from memory import get_messages
from ai import ask_ai, extract_memory
from database import save_message, save_memory, get_recent_messages, clear_history
import memory
from prompt_builder import build_prompt




async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "👋 Hello!\n\nI'm Navee.\nAsk me anything."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = """
🤖 Navee Commands

/start - Start the bot

/help - Show commands

/clear - Clear conversation memory

/history - Show recent conversation

/about - About Navee
"""

    await update.message.reply_text(text)

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = """
🤖 Navee AI Assistant

Version: 1.0

Powered by:
• Telegram
• Groq
• Llama 3.3 70B

Built using Python ❤️
"""

    await update.message.reply_text(text)

async def clear(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.effective_user.id

    clear_history(user_id)

    await update.message.reply_text(
        "✅ Conversation memory cleared!"
    )

async def history(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.effective_user.id

    messages = get_recent_messages(user_id)

    if not messages:

        await update.message.reply_text(
            "No conversation history."
        )

        return

    text = "📝 Recent Conversation\n\n"

    for role, message in messages:

        if role == "user":
            prefix = "👤 You"
        else:
            prefix = "🤖 Navee"

        text += f"{prefix}: {message}\n\n"

    await update.message.reply_text(text)


async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.effective_user.id
    user_message = update.message.text

    from prompt_builder import build_prompt

    messages = build_prompt(user_id, user_message)

    from memory_extractor import extract_memories

    memories = extract_memories(user_message)

    for key, value in memories.items():

        save_memory(
            user_id,
            key,
            value
        )
    try:

        ai_reply = ask_ai(messages)

        save_message(user_id, "user", user_message)
        save_message(user_id, "assistant", ai_reply)

    except Exception as e:

        ai_reply = f"❌ Error:\n{e}"

    await update.message.reply_text(ai_reply)


app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("about", about))
app.add_handler(CommandHandler("clear", clear))
app.add_handler(CommandHandler("history", history))

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        chat
    )
)

print("🤖 Navee is Running...")

app.run_polling()