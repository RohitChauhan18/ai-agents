import os

from openai import OpenAI


def generate_response(prompt: str) -> str:
    if not os.getenv("OPENAI_API_KEY"):
        return "AI is not configured. Please set OPENAI_API_KEY."

    messages = [
        {"role": "system", "content": "You are a helpful voice assistant. Keep responses concise and conversational."},
        {"role": "user", "content": prompt},
    ]

    try:
        completion = OpenAI(timeout=15, max_retries=0).chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            messages=messages,
            max_tokens=150,
            temperature=0.7,
        )
        return completion.choices[0].message.content.strip()
    except Exception:
        return "I am sorry, I could not generate a response right now."
