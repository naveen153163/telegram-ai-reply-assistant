import json

from openai import OpenAI

from config import GROQ_API_KEY, MODEL_NAME
from prompts import MEMORY_PROMPT

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)


def extract_memories(user_message):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role":"system",
                "content":MEMORY_PROMPT
            },
            {
                "role":"user",
                "content":user_message
            }
        ]
    )

    content = response.choices[0].message.content.strip()

    try:
        return json.loads(content)

    except:

        return {}