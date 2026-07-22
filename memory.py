from database import load_history, load_memories
from prompts import SYSTEM_PROMPT

MAX_HISTORY = 20


def get_messages(user_id, user_message):

    history = load_history(user_id)

    if len(history) > MAX_HISTORY + 1:
        history = [history[0]] + history[-MAX_HISTORY:]

    memories = load_memories(user_id)

    if memories:

        memory_text = "Known facts about the user:\n"

        for key, value in memories:
            memory_text += f"- {key}: {value}\n"

        history.insert(
            1,
            {
                "role": "system",
                "content": memory_text
            }
        )

    history.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    return history