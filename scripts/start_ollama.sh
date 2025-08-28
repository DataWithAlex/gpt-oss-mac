#!/usr/bin/env bash
set -euo pipefail

MODEL="${MODEL:-gpt-oss:20b}"

# Ensure ollama service is running (on mac it auto-starts)
if ! pgrep -x "ollama" >/dev/null; then
  echo "Starting ollama service..."
  ollama serve &
  sleep 2
fi

echo "Pulling ${MODEL} (if not present)..."
ollama pull "${MODEL}" || true

echo "Running ${MODEL}... (Press Ctrl+C to stop)"
ollama run "${MODEL}"
