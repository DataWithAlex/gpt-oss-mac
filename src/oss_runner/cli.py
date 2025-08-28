from __future__ import annotations
import os
import typer
from .chat_llamacpp import ask_llamacpp
from .chat_ollama import ask_ollama

app = typer.Typer(help="Chat with gpt-oss locally via llama.cpp or Ollama.")

@app.command()
def chat(
    backend: str = typer.Option("ollama", "--backend", "-b", help="ollama | llamacpp"),
    prompt: str = typer.Option(..., "--prompt", "-p", help="User prompt"),
    base_url: str = typer.Option(None, "--base-url", "-u", help="Override base URL"),
):
    """
    Send a single prompt and print the response.
    """
    if backend not in {"ollama", "llamacpp"}:
        raise typer.BadParameter("backend must be 'ollama' or 'llamacpp'")

    if backend == "ollama":
        base = base_url or os.environ.get("OSS_BASE_URL", "http://localhost:11434/v1")
        print(ask_ollama(prompt, base=base))
    else:
        base = base_url or os.environ.get("OSS_BASE_URL", "http://localhost:8080/v1")
        print(ask_llamacpp(prompt, base=base))

if __name__ == "__main__":
    app()
