from openai import OpenAI

from config import GROQ_API_KEY, MODEL_NAME

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)


def ask_ai(messages):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages
    )

    return response.choices[0].message.content

def extract_memory(user_message):

    text = user_message.lower()

    if "my name is" in text:

        name = user_message.split("is")[-1].strip()

        return ("name", name)

    if "my favorite language is" in text:

        language = user_message.split("is")[-1].strip()

        return ("favorite_language", language)

    if "i study" in text:

        course = user_message.split("study")[-1].strip()

        return ("course", course)

    return None