import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("YOURAPIKEY"))

def ask_llm(prompt):

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"user","content":prompt}
        ]
    )

    return completion.choices[0].message.content