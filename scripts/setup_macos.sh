#!/usr/bin/env bash
set -euo pipefail

# Install uv (fast Python packaging) if available, else skip
if ! command -v uv &>/dev/null; then
  echo "uv not found; installing via pipx (optional)"
  if command -v pipx &>/dev/null; then
    pipx install uv || true
  fi
fi

# Install llama.cpp and Ollama via Homebrew
if ! command -v brew &>/dev/null; then
  echo "Homebrew not detected. Please install Homebrew first."
  exit 1
fi

echo "Installing llama.cpp and ollama..."
brew install llama.cpp || true
brew install --cask ollama || true

echo "Setup complete."
