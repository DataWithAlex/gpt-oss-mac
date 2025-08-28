from oss_runner.chat_llamacpp import ask_llamacpp
from oss_runner.chat_ollama import ask_ollama

def test_imports():
    assert callable(ask_llamacpp)
    assert callable(ask_ollama)
