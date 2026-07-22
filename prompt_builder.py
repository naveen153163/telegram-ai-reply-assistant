from database import load_history, load_memories
from prompts import SYSTEM_PROMPT

MAX_HISTORY = 20


def build_prompt(user_id, user_message):

    history = load_history(user_id)

    # Keep only recent conversation
    if len(history) > MAX_HISTORY + 1:
        history = [history[0]] + history[-MAX_HISTORY:]

    memories = load_memories(user_id)

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    if memories:

        memory_text = "Known facts about the user:\n\n"

        for key, value in memories:

            memory_text += f"{key}: {value}\n"

        messages.append(
            {
                "role": "system",
                "content": memory_text
            }
        )

    # Skip the system prompt from database history
    messages.extend(history[1:])

    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    return messages