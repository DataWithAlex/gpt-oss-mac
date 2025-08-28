from __future__ import annotations
from openai import OpenAI

def ask_llamacpp(msg: str, base: str = "http://localhost:8080/v1") -> str:
    # llama.cpp server is OpenAI-compatible; API key can be any string
    client = OpenAI(base_url=base, api_key="llama")
    r = client.chat.completions.create(
        model="gpt-oss-20b-mxfp4",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": msg},
        ],
    )
    return r.choices[0].message.content
