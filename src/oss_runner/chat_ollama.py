from __future__ import annotations
from openai import OpenAI

def ask_ollama(msg: str, base: str = "http://localhost:11434/v1") -> str:
    # Ollama exposes OpenAI-compatible endpoints; API key can be any string
    client = OpenAI(base_url=base, api_key="ollama")
    r = client.chat.completions.create(
        model="gpt-oss:20b",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": msg},
        ],
    )
    return r.choices[0].message.content
