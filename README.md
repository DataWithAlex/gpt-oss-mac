# gpt-oss-local

A Mac-friendly starter repo to run **gpt-oss (20B)** locally on Apple Silicon with minimal strain, using either **Ollama** or **llama.cpp (Metal)**. It also supports developing from a **VM or dev container** (inference stays on the macOS host; your Python client talks to it over HTTP).

> TL;DR: Use **Ollama** for easiest local setup, or **llama.cpp** for maximum control (including KV-cache quantization to reduce runtime memory).

---

## Quick start (macOS host)

### 0) Install Homebrew (if needed)
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### 1) One-time setup
```bash
./scripts/setup_macos.sh
```

### 2A) Start **Ollama** (easiest)
```bash
# Pull the model (adjust MODEL if your local name differs)
./scripts/start_ollama.sh
```
This launches the model and exposes an **OpenAI-compatible** API at `http://localhost:11434/v1`.

### 2B) Or start **llama.cpp** (more knobs, incl. KV-cache quant)
```bash
# Downloads GGUF and serves with Metal acceleration
./scripts/start_llamacpp.sh
```
This exposes an **OpenAI-compatible** API at `http://localhost:8080/v1`.

### 3) Talk to it from Python
```bash
uv venv  # or python -m venv .venv
uv pip install -e .  # or pip install -e .
oss-chat --backend ollama --prompt "Explain MXFP4 and Harmony in 3 bullets."
# or
oss-chat --backend llamacpp --prompt "Summarize how KV-cache quantization helps on long contexts."
```

> If `uv` isn’t installed, replace `uv` with `python -m venv .venv && source .venv/bin/activate && pip install -e .`

---

## Backends

### Ollama
- Default model name is set to `gpt-oss:20b` in `scripts/start_ollama.sh`. If your local tag differs, edit that file.
- You can pass small options (like context size) in a custom `Modelfile` or via client params; for everyday prompts, keep the context moderate.

### llama.cpp (Metal)
- The `start_llamacpp.sh` script uses a Hugging Face repo name placeholder (`ggml-org/gpt-oss-20b-GGUF`). If your GGUF weights live elsewhere, change `HF_REPO` in the script.
- **KV-cache quantization** (to reduce runtime memory for long contexts) is toggled with `--cache-type-k` and `--cache-type-v`. E.g. `q8_0` is a good starting point:
  ```bash
  --cache-type-k q8_0 --cache-type-v q8_0
  ```
  You can go more aggressive (e.g. `q4_0`) if you need more savings, at some quality/speed trade-off.
- Control memory and throughput with:
  - `--ctx-size` (total context window)
  - `-b` / `-ub` (batch / micro-batch)
  - `-ngl 99` (max Metal offload)

> Tip: On a 32‑GB M1 Max, keep overall RAM usage comfortable by moderating context length and enabling KV-cache quant if you’re doing long chats. Avoid heavy system swapping for best interactivity.

---

## Using a VM (UTM / Apple Virtualization)

You can isolate Python development in an **ARM64 Ubuntu VM**, while keeping inference on the **macOS host** for Metal acceleration.

1. Run **Ollama** or **llama.cpp** on the **host** (as above).
2. In the VM, install Python deps and run the client:
   ```bash
   git clone <your-fork> && cd gpt-oss-local
   python -m venv .venv && source .venv/bin/activate
   pip install -e .
   # Point to host:
   export OSS_BASE_URL="http://<host-ip>:8080/v1"   # llama.cpp
   # or
   export OSS_BASE_URL="http://<host-ip>:11434/v1"  # ollama
   oss-chat --backend llamacpp --prompt "Hello from VM"
   ```
3. If host-IP routing is tricky, set up an SSH tunnel or port forward.

> Dev Containers (Docker) also work well for Python isolation, but still run inference on the macOS host and call it via HTTP from the container.

---

## Repo layout

```
gpt-oss-local/
├─ README.md
├─ pyproject.toml
├─ .gitignore
├─ src/oss_runner/
│  ├─ __init__.py
│  ├─ cli.py
│  ├─ chat_llamacpp.py
│  ├─ chat_ollama.py
│  └─ harmony_helpers.py
├─ scripts/
│  ├─ setup_macos.sh
│  ├─ start_llamacpp.sh
│  └─ start_ollama.sh
├─ .devcontainer/
│  └─ devcontainer.json
└─ tests/
   └─ smoke_test.py
```

---

## Notes on prompting / Harmony

The clients send standard OpenAI-style chat messages (`system`/`user` roles). If you need a specific “Harmony” formatting/template, centralize it in `src/oss_runner/harmony_helpers.py` and import it from both clients.

---

## License

MIT (for this scaffold). Check the license of any model weights or third‑party repos you use.
