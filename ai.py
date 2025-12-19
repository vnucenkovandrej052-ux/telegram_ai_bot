import openai
from config import OPENAI_API_KEY

openai.api_key = OPENAI_API_KEY

def ask_ai(question):
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Ты помощник для школьников. Объясняй просто."},
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content